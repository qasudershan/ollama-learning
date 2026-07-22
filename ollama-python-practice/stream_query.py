import ollama

stream = ollama.chat(
    model="llama3",
    messages=[{"role": "user", "content": "Explain what an API is in 3 sentences."}],
    stream=True
)

for chunk in stream:
    print(chunk["message"]["content"], end="", flush=True)

print()  # newline at the end
