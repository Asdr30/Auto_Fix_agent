import re
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def make(model):
    return ChatGoogleGenerativeAI(model=model, timeout=30, max_retries=3)

llm = make("gemini-3.5-flash-lite").with_fallbacks([make("gemini-3.8-flash")])

def write_code(task: str, old_code: str = "", error: str = "") -> str:
    prompt = f"Write Python code for this task. Print the result. Return only code.\nTask: {task}"
    if error:
        prompt += f"\n\nThis code failed:\n{old_code}\n\nError:\n{error}\nFix it."
    reply = llm.invoke(prompt).text
    return re.sub(r"^```\w*\n|```$", "", reply.strip()).strip()

def write_checks(task: str, code: str) -> str:
    prompt = (
        "Write 3 to 5 Python asserts to check that the code does the task. "
        "Work out expected values from the task, not from the code. "
        "Give each assert a message. Don't redefine the code. Return only code.\n"
        f"Task: {task}\nCode:\n{code}"
    )
    reply = llm.invoke(prompt).text
    return re.sub(r"^```\w*\n|```$", "", reply.strip()).strip()

if __name__ == "__main__":
    from sandbox.e2b_runner import run
    code = write_code("sum of the first 10 prime numbers")
    print(code)
    print(run(code))