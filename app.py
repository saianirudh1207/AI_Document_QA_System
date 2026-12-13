
import streamlit as st
from answer_generator import generate_answer

st.set_page_config(
    page_title="AI Document QA System",
    page_icon="📚",
    layout="centered"
)

st.title("📚 AI Document Question Answering System")

st.write(
    "Ask questions about the MSRUAS Examination Regulations - 2023."
)

st.divider()

question = st.text_input(
    "Enter your question:",
    placeholder="Example: What are the eligibility requirements?"
)

if st.button("Get Answer", type="primary"):
    if question.strip():
        with st.spinner("Searching the document..."):
            answer = generate_answer(question)

        st.subheader("Answer")
        st.write(answer)
    else:
        st.warning("Please enter a question.")

st.divider()
st.caption("Powered by Python, PyMuPDF and Knowledge Base Search.")
