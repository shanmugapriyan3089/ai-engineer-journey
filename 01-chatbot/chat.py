import ollama

name = input("Your name: ")
print("Hello", name)

# the notebook: it starts with the instructions
messages = [{"role": "system", "content": f"The user's name is {name}. Answer briefly."}]

while True:
    question = input("What is your question? ")

    if question == "bye":
        break

    # 1. write your question in the notebook
    messages.append({"role": "user", "content": question})

    # 2. send the WHOLE notebook to the AI
    reply = ollama.chat("llama3.2", messages=messages)
    answer = reply["message"]["content"]
    print(answer)

    # 3. write the AI's answer in the notebook
    messages.append({"role": "assistant", "content": answer})