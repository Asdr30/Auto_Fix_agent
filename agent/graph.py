from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from agent.coder import write_code
from sandbox.e2b_runner import run
from time import perf_counter

class State(TypedDict, total=False):
    task: str
    code: str
    stdout: str
    error: str | None
    attempts: int

def create(s: State):
    code = write_code(s["task"], s.get("code", ""), s.get("error") or "")
    return {"code": code, "attempts": s.get("attempts", 0) + 1}

def execute(s: State):
    return run(s["code"])          # returns stdout and error

def route(s: State):
    if not s["error"] or s["attempts"] >= 3:
        return END
    return "create"

def timed(fn):
    def wrapper(s):
        t = perf_counter()
        out = fn(s)
        print(f"{fn.__name__}: {perf_counter() - t:.1f}s")
        return out
    return wrapper

g = StateGraph(State)
g.add_node("create", timed(create))
g.add_node("execute", timed(execute))
g.add_edge(START, "create")
g.add_edge("create", "execute")
g.add_conditional_edges("execute", route, ["create", END])
app = g.compile()

if __name__ == "__main__":
    task = input("Task: ")
    start = perf_counter()  
    r = app.invoke({"task": task})
    elapsed = perf_counter() - start
    status = "FAILED" if r["error"] else "PASSED"
    print(status, "after", r["attempts"], "attempt(s)")
    print(r["code"])
    print(r["error"] or r["stdout"])
    print(f"Total time: {elapsed:.2f} seconds")