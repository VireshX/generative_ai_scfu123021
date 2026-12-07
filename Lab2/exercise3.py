from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API")
)

CODING_SYSTEM = """
You are a Python debugging assistant.

Your task is to debug the Python code provided by the user.

Rules:
1. Identify the error using the given error message.
2. Return the corrected Python code.
3. Give exactly one short explanation.
4. Clearly separate the corrected code and explanation.
5. Do not add unnecessary information.

Use this exact output format:

CORRECTED CODE:
<corrected code>

EXPLANATION:
<one-line explanation>
"""

print("Python Coding Assistant")
print("Type END after entering the broken code.")
print("Type exit to stop.")

while True:
    print("\nEnter the broken Python code:")

    code_lines = []

    while True:
        line = input()

        if line == "END":
            break

        code_lines.append(line)

    broken_code = "\n".join(code_lines)

    error_message = input("\nEnter the error message: ")

    if error_message.lower() == "exit":
        print("Exiting coding assistant.")
        break

    user_prompt = f"""
Broken Python Code:
{broken_code}

Error Message:
{error_message}

Debug the code and return the corrected code and one-line explanation.
"""

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": CODING_SYSTEM
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        model="openai/gpt-oss-20b"
    )

    response = chat_completion.choices[0].message.content.strip()

    print(response)