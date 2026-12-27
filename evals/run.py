from agent.graph import app
from sandbox.e2b_runner import run
from evals.tasks import TASKS

fixed = false_pass = 0
for t in TASKS:
    r = app.invoke({"task": f"{t['task']}\nFix this code:\n{t['code']}"})
    ok = run(r["code"] + "\n" + t["hidden"])["error"] is None
    fixed += ok
    false_pass += (not r["error"]) and not ok
    print("fixed" if ok else "NOT fixed", r["attempts"], "attempt(s)")

print(f"Fixed {fixed}/{len(TASKS)}, false passes: {false_pass}")