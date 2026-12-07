import ollama

conversation = []

print("Mini Chatbot")
print("Type 'exit' to stop.\n")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("Bot: Goodbye!")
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

    print("Bot:", bot_message)

    conversation.append({
        "role": "assistant",
        "content": bot_message
    })



# To build a simple chatbot using Ollama that maintains conversation history.

# Model Used:
# Llama 3.2 3B

# Tool:
# Ollama

# Why does the chatbot need to remember previous messages?
# The chatbot needs previous messages to understand the context of the conversation. The previous user and assistant 
# messages are stored and 
# sent to the model with the new message.

# What happens if you drop the conversation history?
# If the conversation history is removed, the model cannot access the previous messages. It may not 
# understand references to earlier parts of the conversation.

# What is the difference between this and a single one-off prompt?
# A one-off prompt sends one request and receives one response. 
# A chatbot maintains conversation history, allowing it to answer follow-up questions using previous context.

# Conclusion:
# A chatbot becomes more useful when it maintains conversation history. This allows the model to understand previous 
# messages and provide context-aware responses.