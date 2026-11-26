import streamlit as st
from groq import Groq

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="HealthBOt",
    page_icon="🤖",
    layout="centered"
)

# ---------------- API KEY ----------------
# Paste your Groq API key between the quotes.
GROQ_API_KEY = "API KEY"

# ---------------- CHATBOT UI ----------------
st.title("🤖 AI Chatbot")
st.caption("Powered by Streamlit and Groq")

with st.sidebar:
    st.header("⚙️ Settings")

    model = st.selectbox(
        "Choose AI Model",
        [
            "openai/gpt-oss-20b",
            
        ]
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("Ask questions, learn coding, or explore ideas!")

# ---------------- INITIALIZE CHAT ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- DISPLAY CHAT HISTORY ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------
prompt = st.chat_input("Type your message here...")

if prompt:
    # Display and save the user's message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Validate API key
    if (
        not GROQ_API_KEY
        or GROQ_API_KEY == "PASTE_YOUR_GROQ_API_KEY_HERE"
    ):
        st.error("Please add your Groq API key in chatbot.py.")
        st.stop()

    # Generate AI response
    try:
        client = Groq(api_key=GROQ_API_KEY)

        with st.chat_message("assistant"):
            with st.spinner("AI is thinking..."):
                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a helpful AI assistant. "
                                "Give clear, accurate, friendly answers. "
                                "Explain programming concepts simply "
                                "when asked."
                            )
                        },
                        *st.session_state.messages
                    ],
                    temperature=0.7,
                    max_tokens=2048
                )

                answer = response.choices[0].message.content
                st.markdown(answer)

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        st.error(f"Something went wrong: {e}")