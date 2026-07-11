import streamlit as st
from groq import Groq

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🤖",
    layout="centered"
)

# ---------------- API ----------------
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

# ---------------- UI ----------------
st.title("🤖 AI Learning Buddy")

topic = st.selectbox(
    "Choose a Topic",
    [
        "Python Basics",
        "Machine Learning",
        "Artificial Intelligence",
        "Data Structures",
        "Operating Systems"
    ]
)
activity = st.radio(
    "Choose an Activity",
    [
        "Explain Topic",
        "Real-Life Example",
        "Quiz",
        "Feedback"
    ]
)

if st.button("Generate"):

    if activity == "Explain Topic":
        prompt = f"""
        Explain {topic} in simple language for beginners.
        Give important points.
        """

    elif activity == "Real-Life Example":
        prompt = f"""
        Give one simple real-life example of {topic}.
        Explain it so that a beginner can easily understand.
        """

    elif activity == "Quiz":
        prompt = f"""
        Create 5 multiple-choice questions on {topic}.
        Each question should have four options (A, B, C, D).
        Provide the correct answer after each question.
        """

    elif activity == "Feedback":
        prompt = f"""
        Give study tips and learning advice for {topic}.
        Mention common mistakes beginners make and how to avoid them.
        """

    with st.spinner("🤖 AI is thinking..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

    st.success("Done!")

    st.write(response.choices[0].message.content)
    