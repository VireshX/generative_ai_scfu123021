import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

client = InferenceClient(
    api_key=os.environ["HF_TOKEN"]
)

from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()
client = Groq(
    api_key=os.getenv("GROQ_API")
)


response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Explain Generative AI in simple words."
        }
    ]
)

print(response.choices[0].message.content)