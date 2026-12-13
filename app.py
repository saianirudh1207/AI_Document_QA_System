
import json
import streamlit as st
from pathlib import Path

from question_processor import process_question


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# FILE PATHS
# ==================================================

BASE_DIR = Path(__file__).parent

KB_FILE = BASE_DIR / "knowledge_base" / "knowledge_base.json"
EXTRACTED_FILE = BASE_DIR / "knowledge_base" / "extracted_data.json"


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #080F1E;
    color: #E2E8F0;
}

[data-testid="stSidebar"] {
    background-color: #101B30;
    border-right: 1px solid #263B5C;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #60A5FA;
    margin-bottom: 5px;
}

.subtitle {
    color: #94A3B8;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-title {
    color: #60A5FA;
    font-size: 23px;
    font-weight: 700;
    margin-top: 15px;
}

.answer-card {
    background: #14243D;
    border: 1px solid #2563EB;
    border-radius: 14px;
    padding: 22px;
    margin-top: 15px;
    line-height: 1.8;
}

.stButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 10px;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

div[data-testid="stMetric"] {
    background-color: #14243D;
    border: 1px solid #263B5C;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD JSON FILES
# ==================================================

@st.cache_data
def load_json_file(file_path):

    if not file_path.exists():
        return {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


# ==================================================
# KNOWLEDGE BASE FUNCTIONS
# ==================================================

def flatten_knowledge(data, category="General"):

    rows = []

    if isinstance(data, dict):

        for key, value in data.items():

            rows.extend(
                flatten_knowledge(value, str(key))
            )

    elif isinstance(data, list):

        for item in data:

            rows.extend(
                flatten_knowledge(item, category)
            )

    else:

        if data is not None and str(data).strip():

            rows.append({
                "Category": category,
                "Knowledge": str(data),
                "Source Page": "Not specified"
            })

    return rows


# ==================================================
# QUESTION PROCESSING
# ==================================================

def get_question_results(question):

    try:

        results = process_question(question)

        if not results:
            return None, "No relevant information found.", "Not available"

        if isinstance(results, list):
            result = results[0]
        else:
            result = results

        if isinstance(result, dict):

            answer = (
                result.get("answer")
                or result.get("content")
                or result.get("text")
                or str(result)
            )

            page = (
                result.get("page_number")
                or result.get("source_page")
                or result.get("page")
                or "Not available"
            )

        else:

            answer = str(result)
            page = "Not available"

        return result, answer, page

    except Exception as error:

        return None, f"An error occurred: {error}", "Not available"


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
    <h1 style='color:#60A5FA;font-size:30px;'>
        🧠 DocuMind AI
    </h1>

    <p style='color:#94A3B8;'>
        Intelligent Document Question Answering
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "MAIN MENU",
        [
            "Question Answering",
            "Knowledge Base",
            "System Evaluation"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 📄 DOCUMENT")

    st.write("MSRUAS Examination Regulations-2023")

    st.divider()

    st.caption("Powered by Python and Streamlit")


# ==================================================
# PAGE 1: QUESTION ANSWERING
# ==================================================

if page == "Question Answering":

    st.markdown(
        '<div class="main-title">🧠 DocuMind AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Ask questions and get answers from your document.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Ask Your Question</div>',
        unsafe_allow_html=True
    )

    sample_questions = [
        "Select a sample question",
        "What are the eligibility criteria for University Examination?",
        "What is an Admission Ticket?",
        "How can students download their Admission Ticket?",
        "What should students bring to the examination room?",
        "How can supplementary examination candidates register?"
    ]

    selected_question = st.selectbox(
        "Choose a sample question",
        sample_questions
    )

    question = st.text_area(
        "Enter your question",
        value="" if selected_question == "Select a sample question"
        else selected_question,
        placeholder="Example: What are the eligibility criteria?",
        height=100
    )

    col1, col2 = st.columns(2)

    with col1:

        ask_button = st.button(
            "🔍 Find Answer",
            use_container_width=True
        )

    with col2:

        clear_button = st.button(
            "🗑️ Clear",
            use_container_width=True
        )

    if clear_button:
        st.rerun()

    if ask_button:

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            with st.spinner("Searching Knowledge Base..."):

                result, answer, page_number = get_question_results(
                    question.strip()
                )

            st.markdown(
                '<div class="section-title">Answer</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="answer-card">{answer}</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Source PDF Page", str(page_number))

            with col2:
                st.metric(
                    "Status",
                    "Answer Found" if result else "No Result"
                )

            if result:

                with st.expander("View Retrieved Information"):

                    if isinstance(result, (dict, list)):
                        st.json(result)
                    else:
                        st.write(result)


# ==================================================
# PAGE 2: KNOWLEDGE BASE
# ==================================================

elif page == "Knowledge Base":

    st.markdown(
        '<div class="main-title">🧠 Knowledge Base Explorer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Explore, search and inspect document knowledge.</div>',
        unsafe_allow_html=True
    )

    kb_data = load_json_file(KB_FILE)

    extracted_data = load_json_file(EXTRACTED_FILE)

    rows = flatten_knowledge(kb_data)

    page_count = (
        len(extracted_data)
        if isinstance(extracted_data, list)
        else 0
    )

    categories = sorted(
        set(row["Category"] for row in rows)
    )

    # OVERVIEW

    st.markdown(
        '<div class="section-title">Knowledge Base Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Knowledge Categories", len(categories))

    c2.metric("Knowledge Entries", len(rows))

    c3.metric("Extracted Pages", page_count)

    c4.metric("Data Format", "JSON")

    st.divider()

    # SEARCH

    st.markdown(
        '<div class="section-title">Search Knowledge</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "Search Knowledge Base",
        placeholder="Search attendance, examination, admission ticket..."
    )

    selected_category = st.selectbox(
        "Filter by Category",
        ["All Categories"] + categories
    )

    filtered_rows = rows.copy()

    if selected_category != "All Categories":

        filtered_rows = [
            row for row in filtered_rows
            if row["Category"] == selected_category
        ]

    if search:

        filtered_rows = [
            row for row in filtered_rows
            if search.lower() in row["Knowledge"].lower()
            or search.lower() in row["Category"].lower()
        ]

    st.divider()

    # TABLE

    st.markdown(
        '<div class="section-title">Knowledge Entries</div>',
        unsafe_allow_html=True
    )

    st.caption(f"Showing {len(filtered_rows)} entries")

    if filtered_rows:

        st.dataframe(
            filtered_rows,
            use_container_width=True,
            hide_index=True,
            height=400
        )

    else:

        st.info(
            "No knowledge entries found. Check your JSON file."
        )

    st.divider()

    # JSON VIEWER

    st.markdown(
        '<div class="section-title">Structured Knowledge Base</div>',
        unsafe_allow_html=True
    )

    with st.expander("🌳 View Knowledge Base JSON"):
        st.json(kb_data)

    with st.expander("📄 View Extracted Document Data"):
        st.json(extracted_data)

    # DOWNLOAD

    if kb_data:

        json_bytes = json.dumps(
            kb_data,
            indent=4,
            ensure_ascii=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Knowledge Base JSON",
            data=json_bytes,
            file_name="knowledge_base.json",
            mime="application/json"
        )


# ==================================================
# PAGE 3: SYSTEM EVALUATION
# ==================================================

elif page == "System Evaluation":

    st.markdown(
        '<div class="main-title">📊 System Evaluation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Evaluate the system using predefined test questions.</div>',
        unsafe_allow_html=True
    )

    test_cases = [

        {
            "question": "What are the eligibility criteria for University Examination?",
            "keywords": ["attendance", "CE marks", "fees"]
        },

        {
            "question": "What information is provided in an Admission Ticket?",
            "keywords": ["courses", "eligible", "examination"]
        },

        {
            "question": "How can students download their Admission Ticket?",
            "keywords": ["ERP System", "download", "Admission Ticket"]
        },

        {
            "question": "How do supplementary examination candidates register?",
            "keywords": ["RUAS Portal", "prescribed fee"]
        },

        {
            "question": "What should candidates produce in the examination room?",
            "keywords": ["ID card", "Admission Ticket"]
        }

    ]

    st.markdown(
        '<div class="section-title">Test Cases</div>',
        unsafe_allow_html=True
    )

    st.write(
        "The system checks expected keywords in the retrieved answers."
    )

    if st.button(
        "▶ Run System Evaluation",
        use_container_width=True
    ):

        passed = 0
        failed = 0

        evaluation_results = []

        progress = st.progress(0)

        for index, test in enumerate(test_cases):

            result, answer, source_page = get_question_results(
                test["question"]
            )

            answer_text = answer.lower()

            matched = [
                keyword for keyword in test["keywords"]
                if keyword.lower() in answer_text
            ]

            missing = [
                keyword for keyword in test["keywords"]
                if keyword.lower() not in answer_text
            ]

            is_passed = (
                len(missing) == 0 and result is not None
            )

            if is_passed:
                passed += 1
                status = "PASS"
            else:
                failed += 1
                status = "FAIL"

            evaluation_results.append({

                "Test Case": index + 1,
                "Question": test["question"],
                "Status": status,
                "Matched Keywords": ", ".join(matched),
                "Missing Keywords": ", ".join(missing),
                "Source Page": source_page

            })

            progress.progress(
                (index + 1) / len(test_cases)
            )

        total = len(test_cases)

        accuracy = (
            (passed / total) * 100
            if total else 0
        )

        st.divider()

        st.markdown(
            '<div class="section-title">Evaluation Results</div>',
            unsafe_allow_html=True
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Test Cases", total)

        c2.metric("Passed", passed)

        c3.metric("Failed", failed)

        st.metric(
            "Keyword Pass Rate",
            f"{accuracy:.2f}%"
        )

        st.progress(accuracy / 100)

        st.dataframe(
            evaluation_results,
            use_container_width=True,
            hide_index=True
        )

        st.info(
            "This is a keyword-based pass rate, not full semantic accuracy."
        )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("""
<div style='text-align:center;color:#64748B;padding:10px;'>
    🧠 DocuMind AI
    <br>
    AI-Based Document Question Answering System
    <br>
    Built using Python and Streamlit
</div>
""", unsafe_allow_html=True)
