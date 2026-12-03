
import os
import json
import streamlit as st
from openai import OpenAI

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="My AI ChatGPT",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 My AI ChatGPT")
st.caption("Your personal AI assistant")

# ---------------- MEMORY ----------------

MEMORY_FILE = "chat_memory.json"


def load_memory():
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4, ensure_ascii=False)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "memory" not in st.session_state:
    st.session_state.memory = load_memory()

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.header("⚙️ Settings")

    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        help="Enter your OpenAI API key."
    )

    model = st.selectbox(
        "Choose AI model",
        ["gpt-5.5", "gpt-5.4", "gpt-4.1-mini"]
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    if st.button("🧠 Clear Memory", use_container_width=True):
        st.session_state.memory = []
        save_memory([])
        st.success("Memory cleared!")

    st.divider()
    st.subheader("🧠 Saved Memory")

    if st.session_state.memory:
        for item in st.session_state.memory:
            st.write("• " + item)
    else:
        st.caption("No memories saved yet.")

# ---------------- API CLIENT ----------------

api_key = api_key.strip() if api_key else os.getenv("OPENAI_API_KEY", "")

client = None

if api_key:
    client = OpenAI(api_key=api_key)

# ---------------- SYSTEM INSTRUCTIONS ----------------

instructions = """
You are a helpful, intelligent AI assistant similar to ChatGPT.

Your behavior:
- Give accurate and useful answers.
- Explain difficult topics simply.
- Help with Python, coding and debugging.
- Write emails, documents and summaries.
- Be friendly and respectful.
- Use clear formatting.
- If you do not know something, say so.
"""

if st.session_state.memory:
    instructions += "\n\nFacts the user asked you to remember:\n"
    instructions += "\n".join(
        "- " + item for item in st.session_state.memory
    )

# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- CHAT INPUT ----------------

prompt = st.chat_input("Message your AI assistant...")

if prompt:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Remember information
    if prompt.lower().startswith("remember that "):

        fact = prompt[len("remember that "):].strip()

        if fact:
            st.session_state.memory.append(fact)
            save_memory(st.session_state.memory)

            answer = "🧠 I have saved that information for future conversations."

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            with st.chat_message("assistant"):
                st.markdown(answer)

    # Forget memory
    elif prompt.lower().strip() == "forget everything":

        st.session_state.memory = []
        save_memory([])

        answer = "I have cleared the saved memory."

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        with st.chat_message("assistant"):
            st.markdown(answer)

    # Normal AI response
    else:

        if not client:
            answer = (
                "⚠️ Please enter your OpenAI API key in the sidebar "
                "to start chatting."
            )

            with st.chat_message("assistant"):
                st.warning(answer)

        else:
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):

                    try:
                        response = client.responses.create(
                            model=model,
                            instructions=instructions,
                            input=st.session_state.messages[-20:]
                        )

                        answer = response.output_text

                        if not answer:
                            answer = "I couldn't generate a text response."

                        st.markdown(answer)

                    except Exception as error:
                        answer = f"⚠️ API Error: {str(error)}"
                        st.error(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })
