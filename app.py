import google.generativeai as genai

genai.configure(api_key="")

model = genai.GenerativeModel("gemini-2.5-flash")

history = []

print("Chatbot Started!")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    history.append(f"User: {user_input}")

    prompt = "\n".join(history)

    response = model.generate_content(prompt)

    bot_reply = response.text

    history.append(f"Assistant: {bot_reply}")

    print("\nAssistant:", bot_reply)