import ollama

# Conversation history — each message gets appended here
conversation = [
    {"role": "user", "content": "My name is Sudershan. Remember that."}
]

# Turn 1
response = ollama.chat(model="llama3", messages=conversation)
print("Bot:", response["message"]["content"])
conversation.append(response["message"])  # add bot's reply to history

# Turn 2 — ask something that depends on turn 1
conversation.append({"role": "user", "content": "What's my name?"})
response = ollama.chat(model="llama3", messages=conversation)
print("Bot:", response["message"]["content"])
conversation.append(response["message"])

# Turn 3
conversation.append({"role": "user", "content": "Suggest a nickname based on my name."})
response = ollama.chat(model="llama3", messages=conversation)
print("Bot:", response["message"]["content"])
