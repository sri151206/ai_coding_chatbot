import ollama

MODEL = "qwen2.5:1.5b"

print("🤖 Qwen2.5 Chatbot")
print("Type 'exit' to quit.\n")

messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = ollama.chat(
            model="qwen2.5:1.5b",
            messages=messages
        )

        answer = response["message"]["content"]

        print(f"Qwen: {answer}\n")

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        print(f"❌ Error: {e}")