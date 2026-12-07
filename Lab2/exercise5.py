from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API")
)

topic = input("Enter topic: ")

re_explanation_count = 0

prompt = f"""
You are an AI tutor for a first-year college student.

Explain the topic "{topic}" in very simple language.
Use a small example and keep the explanation beginner-friendly.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You are a friendly and patient AI tutor."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print("\nTutor:")
print(response.choices[0].message.content.strip())

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Tutor: Goodbye!")
        break

    if user_input.lower() in [
        "i don't get it",
        "i dont get it",
        "i don't understand",
        "i dont understand",
        "explain again",
        "explain differently"
    ]:
        re_explanation_count += 1

        prompt = f"""
The student does not understand the topic "{topic}".

Re-explain it differently from the previous explanation.
Use a simple real-life analogy and an easy example.
This is re-explanation number {re_explanation_count}.
"""

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a patient AI tutor. Explain difficult concepts in different simple ways."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        print("\nTutor:")
        print(response.choices[0].message.content.strip())
        print("Re-explanation count:", re_explanation_count)

    elif user_input.lower() in [
        "i understand",
        "i understand it",
        "got it",
        "understood"
    ]:
        print("Tutor: Great! Glad you understand.")
        break

    else:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": f"You are a friendly AI tutor helping a first-year student understand {topic}."
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        )

        print("\nTutor:")
        print(response.choices[0].message.content.strip())