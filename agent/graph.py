from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from agent.coder import write_code, write_checks
from sandbox.e2b_runner import run
from time import perf_counter
import sys

class State(TypedDict, total=False):
    task: str
    code: str
    stdout: str
    error: str | None
    attempts: int
    checks: str

def create(s: State):
    code = write_code(s["task"], s.get("code", ""), s.get("error") or "")
    return {"code": code, "attempts": s.get("attempts", 0) + 1}

def execute(s: State):
    checks = s.get("checks") or write_checks(s["task"], s["code"])
    result = run(s["code"] + "\n\n" + checks)
    return {**result, "checks": checks}        # returns stdout and error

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
    if len(sys.argv) > 1:                       # file mode
        with open(sys.argv[1], encoding="utf-8") as f:
            code = f.read()
        error = run(code)["error"]
        if not error:
            sys.exit("Runs without errors. Nothing to fix.")
        start = {"task": "Fix this code", "code": code, "error": error}
    else:                                       # English mode
        start = {"task": input("Task: ")}

    r = app.invoke(start)
    print("FAILED" if r["error"] else "PASSED", "after", r["attempts"], "attempt(s)")
    print(r["code"])
    print(r["error"] or r["stdout"])