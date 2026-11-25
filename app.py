import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

st.set_page_config(page_title="ScholarBridge")

st.title("🎓 ScholarBridge")
st.write("Find scholarships that match your educational profile!")

# Student profile
st.sidebar.header("🎓 Student Profile")

course = st.sidebar.text_input("Course", "B.E. Computer Science")
year = st.sidebar.selectbox("Study Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])
state = st.sidebar.text_input("State", "Karnataka")
income = st.sidebar.text_input("Annual Family Income", "Enter income")
category = st.sidebar.selectbox(
    "Category (optional)",
    ["Not specified", "General", "OBC", "SC", "ST", "EWS"]
)
marks = st.sidebar.text_input("Percentage or CGPA (optional)", "Not specified")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask me about scholarships...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    student_profile = f"""
    Course: {course}
    Study Year: {year}
    State: {state}
    Annual Family Income: {income}
    Category: {category}
    Marks: {marks}
    """

    prompt = f"""
    You are Scholarship Finder AI, an assistant that helps students
    explore scholarship opportunities in India.

    Student Profile:
    {student_profile}

    Help the student explore suitable scholarships.
    Explain eligibility criteria, documents, application steps
    and benefits when information is available.

    Never invent scholarship deadlines, eligibility rules,
    official links or scholarship amounts.

    Clearly advise students to verify information through
    official scholarship portals.

    Student Question: {user_input}
    """

    with st.chat_message("assistant"):
        with st.spinner("Finding scholarship guidance..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                answer = response.text

            except Exception as e:
                answer = f"Error: {e}"

            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )