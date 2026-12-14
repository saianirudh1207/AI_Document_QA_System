
import json
import html
import streamlit as st
from pathlib import Path

from question_processor import process_question


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).parent
KB_FILE = BASE_DIR / "knowledge_base" / "knowledge_base.json"
EXTRACTED_FILE = BASE_DIR / "knowledge_base" / "extracted_data.json"


# =====================================================
# PROFESSIONAL ENTERPRISE THEME
# =====================================================

st.markdown("""
<style>

.stApp {
    background: #F4F6F8;
    color: #1F2937;
    font-family: Arial, sans-serif;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #202A35;
    border-right: 1px solid #344252;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px 5px;
}

/* Main content */

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

.main-heading {
    color: #17212B;
    font-size: 32px;
    font-weight: 750;
    margin-bottom: 4px;
}

.sub-heading {
    color: #718096;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-heading {
    color: #263445;
    font-size: 21px;
    font-weight: 700;
    margin-top: 18px;
    margin-bottom: 12px;
}

/* Cards */

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E1E7ED;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0 2px 7px rgba(15, 23, 42, 0.04);
}

div[data-testid="stMetricLabel"] {
    color: #718096;
}

div[data-testid="stMetricValue"] {
    color: #17212B;
    font-weight: 750;
}

/* Answer card */

.answer-card {
    background: #FFFFFF;
    border: 1px solid #DCE5E0;
    border-left: 5px solid #138A5B;
    border-radius: 12px;
    padding: 24px;
    color: #263445;
    line-height: 1.8;
    margin-top: 12px;
}

/* Inputs */

.stTextInput input,
.stTextArea textarea {
    background: #FFFFFF;
    color: #1F2937;
    border: 1px solid #D7DEE6;
    border-radius: 9px;
}

div[data-baseweb="select"] > div {
    background: #FFFFFF;
    border-color: #D7DEE6;
}

/* Buttons */

.stButton > button {
    background: #138A5B;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    min-height: 42px;
}

.stButton > button:hover {
    background: #0F704A;
    color: #FFFFFF;
    border: none;
}

/* Download button */

.stDownloadButton > button {
    background: #263445;
    color: white;
    border-radius: 8px;
    border: none;
}

/* Tables */

[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border-radius: 10px;
}

/* Dividers */

hr {
    border-color: #E0E6EC;
}

/* Footer */

.footer {
    text-align: center;
    color: #84909D;
    font-size: 13px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD JSON FILES
# =====================================================

@st.cache_data
def load_json_file(file_path):

    if not file_path.exists():
        return {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


# =====================================================
# KNOWLEDGE BASE FUNCTIONS
# =====================================================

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


# =====================================================
# QUESTION PROCESSING
# =====================================================

def get_question_results(question):

    try:

        results = process_question(question)

        if not results:
            return None, "No relevant information found.", "Not available"

        result = results[0] if isinstance(results, list) else results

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


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:12px 5px 18px 5px;">
        <div style="font-size:30px;font-weight:800;color:#FFFFFF;">
            🧠 DocuMind AI
        </div>
        <div style="font-size:12px;color:#AAB7C4;">
            Intelligent Document Assistant
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown(
        "<p style='color:#94A3B8;font-size:11px;font-weight:bold;'>WORKSPACE</p>",
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Question Answering",
            "Knowledge Base",
            "System Evaluation",
            "Document Details"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown(
        "<p style='color:#94A3B8;font-size:11px;font-weight:bold;'>CURRENT DOCUMENT</p>",
        unsafe_allow_html=True
    )

    st.markdown("📄 **MSRUAS Examination Regulations-2023**")

    st.markdown("""
    <div style="
        background:#2C3947;
        padding:12px;
        border-radius:8px;
        margin-top:20px;
        font-size:12px;
        color:#C8D2DC;">
        <b>System Status</b><br>
        <span style="color:#4ADE80;">●</span> Application Interface Ready
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# PAGE 1: QUESTION ANSWERING
# =====================================================

if page == "Question Answering":

    st.markdown(
        '<div class="main-heading">Question Answering</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">Ask questions and retrieve information from your document.</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown("### Ask your document")

    with col2:
        st.markdown(
            "<div style='text-align:right;color:#138A5B;font-size:13px;'>"
            "● Document selected</div>",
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
        "Sample questions",
        sample_questions
    )

    question = st.text_area(
        "Enter your question",
        value="" if selected_question == "Select a sample question"
        else selected_question,
        placeholder="Ask anything about the examination regulations...",
        height=110
    )

    col1, col2 = st.columns([1, 5])

    with col1:
        ask_button = st.button(
            "Search Answer",
            use_container_width=True
        )

    with col2:
        clear_button = st.button(
            "Clear",
            use_container_width=True
        )

    if clear_button:
        st.rerun()

    if ask_button:

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            with st.spinner("Searching document information..."):

                result, answer, page_number = get_question_results(
                    question.strip()
                )

            st.markdown(
                '<div class="section-heading">Retrieved Answer</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="answer-card">{html.escape(str(answer))}</div>',
                unsafe_allow_html=True
            )

            st.write("")

            c1, c2 = st.columns(2)

            c1.metric(
                "Source PDF Page",
                str(page_number)
            )

            c2.metric(
                "Retrieval Status",
                "Answer Found" if result else "No Result"
            )

            if result:

                with st.expander("View Retrieved Information"):

                    if isinstance(result, (dict, list)):
                        st.json(result)
                    else:
                        st.write(result)


# =====================================================
# PAGE 2: KNOWLEDGE BASE
# =====================================================

elif page == "Knowledge Base":

    st.markdown(
        '<div class="main-heading">Knowledge Base</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">Explore and manage the extracted document information.</div>',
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

    st.markdown(
        '<div class="section-heading">Knowledge Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Categories", len(categories))
    c2.metric("Knowledge Entries", len(rows))
    c3.metric("Extracted Pages", page_count)
    c4.metric("Storage Format", "JSON")

    st.divider()

    st.markdown(
        '<div class="section-heading">Search Knowledge</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "Search",
        placeholder="Search attendance, examination, admission ticket..."
    )

    selected_category = st.selectbox(
        "Category",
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

    st.markdown(
        '<div class="section-heading">Knowledge Entries</div>',
        unsafe_allow_html=True
    )

    st.caption(f"{len(filtered_rows)} matching entries")

    if filtered_rows:

        st.dataframe(
            filtered_rows,
            use_container_width=True,
            hide_index=True,
            height=420
        )

    else:

        st.info("No matching knowledge entries found.")

    st.divider()

    with st.expander("View Structured Knowledge Base JSON"):
        st.json(kb_data)

    with st.expander("View Extracted Document Data"):
        st.json(extracted_data)

    if kb_data:

        json_bytes = json.dumps(
            kb_data,
            indent=4,
            ensure_ascii=False
        ).encode("utf-8")

        st.download_button(
            "Download Knowledge Base",
            data=json_bytes,
            file_name="knowledge_base.json",
            mime="application/json"
        )


# =====================================================
# PAGE 3: SYSTEM EVALUATION
# =====================================================

elif page == "System Evaluation":

    st.markdown(
        '<div class="main-heading">System Evaluation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">Evaluate retrieval performance using predefined test cases.</div>',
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
        '<div class="section-heading">Evaluation Setup</div>',
        unsafe_allow_html=True
    )

    st.write(
        f"Total predefined test cases: **{len(test_cases)}**"
    )

    if st.button(
        "Run Evaluation",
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
                keyword
                for keyword in test["keywords"]
                if keyword.lower() in answer_text
            ]

            missing = [
                keyword
                for keyword in test["keywords"]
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

        pass_rate = (
            passed / total * 100
            if total else 0
        )

        st.divider()

        st.markdown(
            '<div class="section-heading">Evaluation Summary</div>',
            unsafe_allow_html=True
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Tests", total)
        c2.metric("Passed", passed)
        c3.metric("Failed", failed)

        st.metric(
            "Keyword Pass Rate",
            f"{pass_rate:.2f}%"
        )

        st.progress(pass_rate / 100)

        st.markdown(
            '<div class="section-heading">Test Results</div>',
            unsafe_allow_html=True
        )

        st.dataframe(
            evaluation_results,
            use_container_width=True,
            hide_index=True
        )

        st.info(
            "The displayed pass rate measures keyword matching, "
            "not complete semantic accuracy."
        )


# =====================================================
# PAGE 4: DOCUMENT DETAILS
# =====================================================

elif page == "Document Details":

    st.markdown(
        '<div class="main-heading">Document Details</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">Information about the source document used by DocuMind AI.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="answer-card">

        <h3 style="color:#138A5B;">📄 MSRUAS Examination Regulations-2023</h3>

        <p><b>Document Type:</b> PDF</p>

        <p><b>Version:</b> March 2023</p>

        <p><b>Processing Library:</b> PyMuPDF</p>

        <p><b>Knowledge Base Format:</b> JSON</p>

        <p><b>Application Framework:</b> Streamlit</p>

        <p><b>Retrieval Method:</b> Keyword Matching and Rule-Based Retrieval</p>

    </div>
    """, unsafe_allow_html=True)

    extracted_data = load_json_file(EXTRACTED_FILE)

    st.markdown(
        '<div class="section-heading">Document Statistics</div>',
        unsafe_allow_html=True
    )

    if isinstance(extracted_data, list):

        st.metric(
            "Extracted PDF Pages",
            len(extracted_data)
        )

    else:

        st.info("Extracted document information is not available.")


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown("""
<div class="footer">
    <b>🧠 DocuMind AI</b><br>
    Intelligent Document Question Answering System<br>
    Developed using Python and Streamlit
</div>
""", unsafe_allow_html=True)
