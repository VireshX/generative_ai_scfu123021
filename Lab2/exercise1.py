from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API")
)

CLUB_SYSTEM = """
You are a college club recommendation assistant.

Your task is to recommend exactly ONE college club based on the student's interests.

Possible clubs:
- Coding Club
- AI/ML Club
- Robotics Club
- Sports Club
- Photography Club
- Music Club
- Drama Club
- Debate Club
- Entrepreneurship Club
- Art Club

Rules:
1. Recommend exactly ONE club.
2. Mention the club name.
3. Give exactly ONE short reason.
4. Keep the response to ONE line.
5. Do not provide multiple recommendations.
"""

while True:

    interests = input("\nEnter your interests (or type 'exit'): ")

    if interests.lower() == "exit":
        print("Exiting chatbot.")
        break

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": CLUB_SYSTEM
            },
            {
                "role": "user",
                "content": interests
            }
        ],
        model="openai/gpt-oss-20b"
    )

    response = chat_completion.choices[0].message.content.strip()

    print("Recommended Club:", response)