
import streamlit as st
import json
import os
from google import genai
from google.genai import types

st.set_page_config(
    page_title="My AI ChatGPT",
    page_icon="🤖",
    layout="wide"
)

MEMORY_FILE = "agent_memory.json"
MODEL = "gemini-3.8-flash"

# Load saved memory
def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

# Save memory
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "memory" not in st.session_state:
    st.session_state.memory = load_memory()

# Sidebar
st.sidebar.title("⚙️ Settings")

api_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password",
    help="Get your key from Google AI Studio"
)

st.sidebar.caption("AI Model: Gemini")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

if st.sidebar.button("🧠 Clear Memory"):
    st.session_state.memory = []
    save_memory([])
    st.rerun()

st.sidebar.divider()

st.sidebar.subheader("🧠 Saved Memory")

if st.session_state.memory:
    for memory in st.session_state.memory:
        st.sidebar.write("• " + memory)
else:
    st.sidebar.caption("No memories saved yet.")

# Main page
st.title("🤖 My AI ChatGPT")
st.caption("Your personal AI assistant")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Message your AI assistant...")

if prompt:

    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Save memory if requested
    if prompt.lower().startswith("remember that "):
        fact = prompt[len("remember that "):].strip()

        if fact and fact not in st.session_state.memory:
            st.session_state.memory.append(fact)
            save_memory(st.session_state.memory)

    # Generate AI response
    with st.chat_message("assistant"):

        if not api_key:
            st.warning(
                "Please enter your Gemini API key in the sidebar."
            )

        else:
            try:
                client = genai.Client(api_key=api_key)

                system_prompt = (
                    "You are a helpful personal AI assistant. "
                    "Answer clearly and naturally. "
                    "Remember these user facts when relevant: "
                    + json.dumps(st.session_state.memory)
                )

                history = []

                for msg in st.session_state.messages:
                    history.append(
                        types.Content(
                            role=msg["role"],
                            parts=[
                                types.Part.from_text(
                                    text=msg["content"]
                                )
                            ]
                        )
                    )

                response = client.models.generate_content(
                    model=MODEL,
                    contents=history,
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                        temperature=0.7
                    )
                )

                answer = response.text

                if not answer:
                    answer = "Sorry, I could not generate a response."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                client.close()

            except Exception as e:
                st.error(f"AI Error: {e}")
