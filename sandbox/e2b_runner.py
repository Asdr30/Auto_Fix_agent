from dotenv import load_dotenv
from e2b_code_interpreter import Sandbox

load_dotenv()

def run(code: str, timeout: int = 30) -> dict:
    try:
        with Sandbox.create() as sbx:   # closes itself afterwards
            ex = sbx.run_code(code, timeout=timeout)
        return {
            "stdout": "".join(ex.logs.stdout),
            "error": ex.error.traceback if ex.error else None,
        }
    except Exception as e:              # timeout, bad key, network
        return {"stdout": "", "error": repr(e)}

if __name__ == "__main__":
    print(run("print(2 + 2)"))
    print(run("1 / 0"))