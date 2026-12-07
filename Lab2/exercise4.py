from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API")
)

text = input("Enter research paper abstract:\n")

prompt = f"""
Summarize the following research paper abstract at two levels.

ABSTRACT:
{text}

Return exactly this format:

2-LINE SUMMARY:
Write exactly 2 lines.

5-LINE SUMMARY:
Write exactly 5 lines.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

result = response.choices[0].message.content.strip()

print("\n" + "=" * 50)
print(result)
print("=" * 50)