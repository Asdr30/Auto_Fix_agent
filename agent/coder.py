import re
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")

def write_code(task: str, old_code: str = "", error: str = "") -> str:
    prompt = f"Write Python code for this task. Print the result. Return only code.\nTask: {task}"
    if error:
        prompt += f"\n\nThis code failed:\n{old_code}\n\nError:\n{error}\nFix it."
    reply = llm.invoke(prompt).text
    return re.sub(r"^```\w*\n|```$", "", reply.strip()).strip()

if __name__ == "__main__":
    from sandbox.e2b_runner import run
    code = write_code("sum of the first 10 prime numbers")
    print(code)
    print(run(code))