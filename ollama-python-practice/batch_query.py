import ollama
import csv
import time

questions = [
    "What is machine learning?",
    "What is a REST API?",
    "What is RAG in the context of LLMs?",
    "What is a hallucination in AI models?"
]

results = []

for question in questions:
    start = time.time()
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": question}]
    )
    duration = round(time.time() - start, 2)
    answer = response["message"]["content"]

    print(f"Q: {question}")
    print(f"A: {answer[:100]}...")  # print first 100 chars as a preview
    print(f"(took {duration}s)\n")

    results.append({
        "question": question,
        "answer": answer,
        "response_time_sec": duration
    })

# Save to CSV
with open("results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["question", "answer", "response_time_sec"])
    writer.writeheader()
    writer.writerows(results)

print("Saved all results to results.csv")
