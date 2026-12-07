import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    api_key=os.environ["HF_TOKEN"]
)

prompt = "Explain Generative AI in simple words."

temperatures = [0.1, 0.7, 1.0]

for temperature in temperatures:
    print("\n" + "=" * 60)
    print(f"TEMPERATURE: {temperature}")
    print("=" * 60)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temperature,
        max_tokens=200
    )

    print(response.choices[0].message.content)

# Which output felt most predictable? Most creative?
# Most predictable: Temperature 0.1
# Most creative: Temperature 1.0

# Does temperature change what the model knows?
# No. Temperature changes the randomness and variation of the output, not the model's knowledge.

# When would you want low temperature? High temperature?
# Low temperature: Coding, factual answers, classification, and structured outputs.
# High temperature: Creative writing, brainstorming, storytelling, and generating ideas.