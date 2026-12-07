from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API")
)

CONTENT_SYSTEM = """
You are a college fest Instagram caption generator.

Your task is to generate exactly 3 Instagram caption options.

Rules:
1. Generate exactly 3 captions.
2. Each caption must be under 30 words.
3. Each caption must include at least one relevant hashtag.
4. Captions should be exciting, creative, and suitable for college students.
5. Do not add explanations.
6. Number the captions as 1, 2, and 3.
"""

fest_name = input("Enter fest name: ")
fest_theme = input("Enter fest theme: ")

user_prompt = f"""
Fest Name: {fest_name}
Fest Theme: {fest_theme}

Generate 3 Instagram captions following the rules.
"""

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": CONTENT_SYSTEM
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ],
    model="openai/gpt-oss-20b"
)

response = chat_completion.choices[0].message.content.strip()

print("\nInstagram Caption Options:\n")
print(response)