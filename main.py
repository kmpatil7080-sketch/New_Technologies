def chatbot_response(message):
    if not message.strip():
        return "Please enter a message."

    message = message.strip()

    if message.lower() == "hello":
        return "Hello! Welcome to my chatbot."

    return f"You said: {message}"


user_message = input("You: ")
response = chatbot_response(user_message)
print("AI:", response)