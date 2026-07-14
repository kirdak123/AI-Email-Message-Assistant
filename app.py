import streamlit as st
from services.gemini_service import rewrite_message

st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="✉️",
    layout="centered"
)

st.title("✉️ AI Email & Message Assistant")

st.write("Rewrite your emails and chat messages using AI.")

message = st.text_area(
    "Enter your message",
    placeholder="Example: Cloud Installation have been completed."
)

tone = st.selectbox(
    "Choose Tone",
    [
    "Professional",
    "Formal",
    "Friendly",
    "Concise",
    "Technical",
    "Executive",
    "Polite",
    "Confident",
    "Apologetic",
    "Simple English"
    ]
)

if st.button("Rewrite"):
    if message.strip():
        with st.spinner("🤖 Rewriting your message..."):
            rewritten = rewrite_message(message, tone)

        st.subheader("✨ Rewritten Message")
        st.success(rewritten)
    else:
        st.warning("Please enter a message.")