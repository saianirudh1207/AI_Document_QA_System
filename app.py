
import streamlit as st
import html
from question_processor import process_question

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #080e1b;
    color: #e8eef9;
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background: #0d1728;
    border-right: 1px solid #1d2b43;
}

[data-testid="stSidebar"] p {
    color: #aabbd2;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #142b4c, #10213b 60%, #102e42);
    border: 1px solid #29476a;
    border-radius: 22px;
    padding: 34px;
    margin-bottom: 28px;
}

.eyebrow {
    color: #54d6ff;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero h1 {
    color: #ffffff;
    font-size: 35px;
    font-weight: 800;
    margin: 12px 0;
}

.hero p {
    color: #b6c8df;
    font-size: 15px;
    line-height: 1.7;
}

.section-title {
    color: #f2f6ff;
    font-size: 20px;
    font-weight: 700;
    margin: 20px 0 12px;
}

.info-card {
    background: #101c30;
    border: 1px solid #263a57;
    border-radius: 15px;
    padding: 20px;
    min-height: 105px;
}

.info-label {
    color: #8fa6c4;
    font-size: 12px;
    margin-bottom: 10px;
}

.info-value {
    color: #ffffff;
    font-size: 20px;
    font-weight: 700;
}

.answer-card {
    background: linear-gradient(145deg, #12243a, #101b2d);
    border: 1px solid #2c4968;
    border-left: 4px solid #38c9f5;
    border-radius: 16px;
    padding: 25px;
    color: #e6f0ff;
    font-size: 16px;
    line-height: 1.9;
    margin-top: 12px;
}

.answer-heading {
    color: #58d8ff;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

.footer {
    color: #71849e;
    font-size: 12px;
    text-align: center;
    padding: 25px 0 5px;
    border-top: 1px solid #1d2b43;
    margin-top: 40px;
}

.stButton > button {
    background: linear-gradient(100deg, #087fca, #14b8d4);
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 46px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #0a9ce9, #22c9e5);
    color: white;
    border: none;
    transform: translateY(-2px);
}

div[data-baseweb="input"] input {
    background: #111e32;
    color: white;
}

div[data-baseweb="select"] > div {
    background: #111e32;
    border-color: #2a405e;
    color: white;
}

label {
    color: #c7d6e9 !important;
}

</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("""
    <div style="padding:12px 0 25px;">
        <div style="font-size:34px;">🧠</div>
        <div style="font-size:22px;font-weight:800;color:white;">
            DocuMind <span style="color:#42cfff;">AI</span>
        </div>
        <div style="font-size:11px;color:#8fa6c4;">
            DOCUMENT INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Navigation")
    st.markdown("🔎  Question Answering")
    st.markdown("📄  Document Knowledge Base")
    st.markdown("📊  System Evaluation")

    st.markdown("---")
    st.markdown("### Current Document")
    st.markdown("📘 **MSRUAS Examination Regulations**")
    st.caption("Version: March 2023")

    st.markdown("---")
    st.markdown("### About")
    st.caption(
        "An academic document question-answering system "
        "built using Python, PyMuPDF and keyword-based retrieval."
    )


# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <div class="eyebrow">AI POWERED DOCUMENT ASSISTANT</div>
    <h1>Ask your documents.<br>Find answers instantly.</h1>
    <p>
        Search the MSRUAS Examination Regulations - 2023.
        Enter a question and get relevant information with its source page.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------- SAMPLE QUESTIONS ----------
st.markdown('<div class="section-title">Explore sample questions</div>',
            unsafe_allow_html=True)

sample_questions = [
    "Select a sample question",
    "What are the eligibility requirements for a candidate to appear in the University Examination?",
    "What information is displayed on the Admission Ticket?",
    "How can candidates download their Admission Tickets?",
    "What should candidates produce in the examination room?",
    "Who finalizes the Continuous Evaluation marks and attendance?",
    "How do candidates register for Supplementary Examinations?"
]

selected = st.selectbox(
    "Choose a question to get started",
    sample_questions,
    label_visibility="collapsed"
)


# ---------- QUESTION INPUT ----------
st.markdown('<div class="section-title">Ask your question</div>',
            unsafe_allow_html=True)

with st.form("question_form"):
    question = st.text_input(
        "Your question",
        placeholder="e.g. What are the eligibility requirements?"
    )

    submitted = st.form_submit_button(
        "✦  Generate Answer",
        use_container_width=True
    )


# ---------- ANSWER ----------
if submitted:
    final_question = question.strip() if question.strip() else (
        selected if selected != "Select a sample question" else ""
    )

    if not final_question:
        st.warning("Please enter or select a question.")

    else:
        with st.spinner("Analyzing your document..."):
            results = process_question(final_question)

        st.session_state["last_question"] = final_question
        st.session_state["last_results"] = results


if "last_question" in st.session_state:
    st.markdown("---")
    st.markdown('<div class="section-title">Answer results</div>',
                unsafe_allow_html=True)

    st.markdown(
        f"**Your question:** {html.escape(st.session_state['last_question'])}"
    )

    results = st.session_state["last_results"]

    if results:
        result = results[0]

        safe_answer = html.escape(
            result.get("answer", "No answer available.")
        )

        safe_topic = html.escape(
            str(result.get("topic", "General"))
        )

        safe_page = html.escape(
            str(result.get("page", "Unknown"))
        )

        st.markdown(f"""
        <div class="answer-card">
            <div class="answer-heading">✦ GENERATED ANSWER</div>
            {safe_answer}
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"""
            <div class="info-card">
                <div class="info-label">KNOWLEDGE TOPIC</div>
                <div class="info-value">📚 {safe_topic}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="info-card">
                <div class="info-label">SOURCE PDF PAGE</div>
                <div class="info-value">📄 {safe_page}</div>
            </div>
            """, unsafe_allow_html=True)

        st.success("Relevant information retrieved from the document.")

    else:
        st.error("No relevant answer found. Try rephrasing your question.")

    if st.button("✕  Clear answer"):
        st.session_state.pop("last_question", None)
        st.session_state.pop("last_results", None)
        st.rerun()


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    DOCUMIND AI · AI DOCUMENT QUESTION ANSWERING SYSTEM<br>
    Built with Python · PyMuPDF · Streamlit
</div>
""", unsafe_allow_html=True)
