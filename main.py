# Define a function that creates a chatbot response
def chatbot_response(message):

    # Check whether the user entered an empty message
    if not message.strip():
        return "Please enter a message."

    # Remove unnecessary spaces
    message = message.strip()

    # Give a special response for hello
    if message.lower() == "hello":
        return "Hello! Welcome to my chatbot."

    # Return the user's message
    return f"You said: {message}"


# Ask the user for a message
user_message = input("You: ")

# Generate the chatbot response
response = chatbot_response(user_message)

# Display the response
print("AI:", response)