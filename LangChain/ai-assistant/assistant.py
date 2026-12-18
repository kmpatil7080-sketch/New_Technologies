
# Load environment variables
from dotenv import load_dotenv

# Import Groq model
from langchain_groq import ChatGroq

# Import prompt components
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

# Import conversation history
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

# Import output parser
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Initialize Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

# Create prompt with conversation history
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a friendly AI Engineering teacher. "
        "Explain topics in simple English. "
        "Remember previous messages in this conversation."
    ),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

# Connect prompt, model and parser
chain = prompt | llm | StrOutputParser()

# Store different conversation sessions
store = {}

# Get conversation history
def get_session_history(session_id: str):

    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]

# Add memory to the chain
assistant = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="question",
    history_messages_key="history"
)

# Generate AI response
def ask_ai(question, session_id):

    response = assistant.invoke(
        {"question": question},
        config={
            "configurable": {
                "session_id": session_id
            }
        }
    )

    return response

# Main application
if __name__ == "__main__":

    print("=" * 45)
    print("      AI ASSISTANT WITH MEMORY")
    print("=" * 45)

    session_id = input("Enter session ID: ").strip()

    if not session_id:
        session_id = "student-001"

    print("\nAssistant is ready!")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            answer = ask_ai(question, session_id)
            print("\nAI:", answer)

        except Exception as error:
            print("\nError:", error)
