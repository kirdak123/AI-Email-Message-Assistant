import streamlit as st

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
    if message:
        st.success("Awesome! AI integration is coming next.")
        st.write("### Original Message")
        st.write(message)

        st.write("### Tone")
        st.write(tone)
    else:
        st.warning("Please enter a message.")

if st.button("Improve Grammar"):
    if message:
        st.success("Awesome! AI integration is coming next.")
        st.write("### Original Message")
        st.write(message)

        st.write("### Tone")
        st.write(tone)
    else:
        st.warning("Please enter a message.")

if st.button("Summarize"):
    if message:
        st.success("Awesome! AI integration is coming next.")
        st.write("### Original Message")
        st.write(message)

        st.write("### Tone")
        st.write(tone)
    else:
        st.warning("Please enter a message.")