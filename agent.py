import json
import os
from datetime import datetime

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

    question = question.lower().strip()

    if not question:
        return "Please enter a question."

    # Greeting
    if any(word in question for word in ["hello", "hi", "hey"]):
        return "Hello! Welcome to CodeRush. How can I help you learn today?"

    # Python questions
    elif "python" in question:
        return (
            "Python is a popular programming language. "
            "It is used in AI, web development, automation "
            "and data science. Start by learning variables, "
            "loops, functions and conditions."
        )

    # HTML questions
    elif "html" in question:
        return (
            "HTML stands for HyperText Markup Language. "
            "It is used to create the structure of web pages."
        )

    # AI questions
    elif "artificial intelligence" in question or "what is ai" in question:
        return (
            "Artificial Intelligence (AI) allows computers "
            "to perform tasks that normally require human intelligence."
        )

    # Study assistance
    elif "study" in question or "learn" in question:
        return (
            "Here is a study tip: Set a small daily goal, "
            "practice regularly and revise what you have learned."
        )

    # Assessment
    elif "assessment" in question or "test" in question:
        return (
            "You can improve your assessment performance by "
            "practicing questions and reviewing your mistakes."
        )

    # Motivation
    elif "motivate" in question or "motivation" in question:
        return (
            "Keep going! Every expert was once a beginner. "
            "Practice every day and believe in yourself."
        )

    else:
        return (
            "I am your CodeRush learning assistant. "
            "I can help with Python, HTML, AI, studying "
            "and assessment preparation. Please ask me a related question."
        )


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