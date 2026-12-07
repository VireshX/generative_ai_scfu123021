import ollama

conversation = [
    {
        "role": "system",
        "content": (
            "You are an AI and Machine Learning tutor. "
            "Explain concepts in simple language. "
            "Assume the student is a beginner. "
            "Give practical examples and step-by-step explanations. "
            "Do not make explanations unnecessarily complicated."
        )
    }
]

print("AI/ML Tutor Chatbot")
print("Type 'exit' to stop.\n")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("Tutor: Goodbye!")
        break

    conversation.append({
        "role": "user",
        "content": user_message
    })

    response = ollama.chat(
        model="llama3.2:3b",
        messages=conversation
    )

    bot_message = response["message"]["content"]

    print("Tutor:", bot_message)

    conversation.append({
        "role": "assistant",
        "content": bot_message
    })


# To customize the chatbot by giving it a specific role as an AI and Machine Learning tutor.

# Role:
# AI/ML Tutor

# Model Used:
# Llama 3.2 3B

# How did the responses change compared to Activity 9?
# In Activity 9, the chatbot was a general-purpose chatbot. In Activity 10, the chatbot was instructed to behave as an 
# AI/ML tutor.

# The customized chatbot gives simpler explanations, beginner-friendly examples, and step-by-step explanations 
# related to AI and Machine Learning.

# Could the same model behave like a completely different assistant just from the instructions?

# Yes. The same underlying model can behave differently depending on the instructions or system prompt given to it. For example,
# it can be instructed to act as a tutor, coding assistant, customer support agent, or writing assistant.
# The model itself has not changed. The instructions change the way it responds and the role it follows.

# What role would you build next, and why?
# I would build a Python Coding Mentor because it could help beginners learn Python through explanations, examples, 
# debugging, and practical coding exercises.

# Conclusion:
# Adding a role or system instruction can significantly change how a chatbot responds. The same LLM can perform 
# different assistant roles depending on the instructions provided to it.