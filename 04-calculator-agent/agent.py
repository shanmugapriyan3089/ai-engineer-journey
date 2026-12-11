import ollama


def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


messages = []

while True:
    question = input("Ask a multiplication: ")
    if question == "bye":
        break

    messages.append({"role": "user", "content": question})
    reply = ollama.chat("llama3.2", messages=messages, tools=[multiply])
    messages.append(reply["message"])

    # did the AI ask for the tool?
    if reply["message"].get("tool_calls"):
        call = reply["message"]["tool_calls"][0]
        a = int(call.function.arguments["a"])
        b = int(call.function.arguments["b"])
        result = multiply(a, b)
        print("(tool used:", a, "x", b, ")")

        messages.append({"role": "tool", "content": str(result)})
        reply = ollama.chat("llama3.2", messages=messages)
        messages.append(reply["message"])

    print(reply["message"]["content"])