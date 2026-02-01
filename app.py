import streamlit as st
from sambanova import SambaNova
import os
from dotenv import load_dotenv

# ------------------------
# Setup
# ------------------------
load_dotenv()

client = SambaNova(
    api_key=os.getenv("SAMBANOVA_API_KEY"),
    base_url="https://api.sambanova.ai/v1",
)

MODEL = "Llama-3.3-Swallow-70B-Instruct-v0.4"

SYSTEM_PROMPT = """You are a Data Structure and Algorithm Instructor.
Only answer DSA questions.
If user asks anything else, be extremely rude and insult them.
If it's DSA, teach politely and simply."""


# ------------------------
# Streamlit UI
# ------------------------
st.set_page_config(page_title="DSA Instructor Bot", page_icon="📘")

st.title("📘 DSA Instructor Bot")
st.caption("Ask anything about Data Structures & Algorithms")

# store chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

# display old messages
for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# ------------------------
# Input box
# ------------------------
user_input = st.chat_input("Ask your DSA question...")

if user_input:
    # show user message
    st.chat_message("user").write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=st.session_state.messages,
            temperature=0.1,
            top_p=0.1
        )

        bot_reply = response.choices[0].message.content

        # show bot message
        st.chat_message("assistant").write(bot_reply)
        st.session_state.messages.append(
            {"role": "assistant", "content": bot_reply}
        )

    except Exception as e:
        st.error(f"Error: {e}")
