import json
import os
from datetime import datetime
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MEMORY_FILE = "member2_memory.json"


# Create or load agent memory
def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return {"history": []}

    return {"history": []}


# Save agent memory
def save_memory(memory):
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)


# AI Agent response generation

def generate_response(question):

    question = question.strip()

    if not question:
        return "Please enter a question."

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""
            You are CodeRush, a friendly AI learning assistant.

            Help students learn programming, Python, HTML,
            artificial intelligence and other technical subjects.

            Explain concepts in simple language with examples.
            Be friendly, clear and beginner-friendly.

            Student's question: {question}
            """
        )

        return response.text

    except Exception as e:
        return f"Gemini API Error: {e}"


# Main agent function
def run_agent(question):

    memory = load_memory()

    answer = generate_response(question)

    memory["history"].append({
        "question": question,
        "answer": answer,
        "time": datetime.now().isoformat()
    })

    save_memory(memory)

    return answer


# Run agent independently
if __name__ == "__main__":

    print("\n================================")
    print("      CODERUSH AI AGENT")
    print("================================")
    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower().strip() == "exit":
            print("Agent: Goodbye! Keep learning!")
            break

        response = run_agent(user_input)

        print("\nAgent:", response, "\n")