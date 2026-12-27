from dotenv import load_dotenv
from e2b_code_interpreter import Sandbox
from pathlib import Path
from e2b import CommandExitException

load_dotenv()

def run(code: str, timeout: int = 30) -> dict:
    try:
        with Sandbox.create() as sbx:   # closes itself afterwards
            ex = sbx.run_code(code, timeout=timeout)
        return {
            "stdout": "".join(ex.logs.stdout),
            "error": ex.error.traceback if ex.error else None,
            "charts":[r.png for r in ex.results if r.png],
        }
    except Exception as e:              # timeout, bad key, network
        return {"stdout": "", "error": repr(e), "charts": []}

def run_tests(folder: str) -> dict:
    with Sandbox.create() as sbx:
        for p in Path(folder).rglob("*.py"):
            sbx.files.write(f"repo/{p.relative_to(folder).as_posix()}", p.read_text(encoding="utf-8"))
        try:
            r = sbx.commands.run("pip install -q pytest && python -m pytest -q", cwd="/home/user/repo")
            return {"passed": True, "log": r.stdout}
        except CommandExitException as e:   # tests failed
            return {"passed": False, "log": e.stdout + e.stderr}

if __name__ == "__main__":
    print(run("print(2 + 2)"))
    print(run("1 / 0"))