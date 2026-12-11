# Create a function that generates chatbot responses
def chatbot_response(message):

    # Remove unnecessary spaces
    message = message.strip()

    # Handle empty messages
    if not message:
        return "Please enter a message."

    # Respond to greetings
    if message.lower() == "hello":
        return "Hello! Welcome to my chatbot."

    # Respond to questions about the chatbot
    if message.lower() == "how are you":
        return "I am doing great! Thanks for asking."

    # Respond to goodbye messages
    if message.lower() == "bye":
        return "Goodbye! Have a nice day."

    # Default response
    return f"You said: {message}"


# Start the chatbot
print("Welcome to Chatbot v2!")
print("Type 'bye' to say goodbye.")

# Keep asking for messages until the user says bye
while True:

    # Get input from the user
    user_message = input("You: ")

    # Generate the chatbot response
    response = chatbot_response(user_message)

    # Display the response
    print("AI:", response)

    # Stop the chatbot when the user types bye
    if user_message.strip().lower() == "bye":
        break