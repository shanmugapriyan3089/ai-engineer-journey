import ollama

name = input("Your name: ")
print("Hello", name)

# the notebook: it starts with the instructions
messages = [{"role": "system", "content": f"You are a friendly cricket coach. The user's name is {name}. Explain everything using cricket examples, in under 3 sentences."}]

while True:
    question = input("What is your question? ")

    if question == "bye":
        break

    # 1. write your question in the notebook
    messages.append({"role": "user", "content": question})

    # 2. send the WHOLE notebook to the AI
    reply = ollama.chat("llama3.2", messages=messages, stream=True)

    answer = ""
    for chunk in reply:
        piece = chunk["message"]["content"]
        print(piece, end="", flush=True)
        answer = answer + piece
    print()

    # 3. write the AI's answer in the notebook
    messages.append({"role": "assistant", "content": answer})