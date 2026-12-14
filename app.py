
import json
import html
from pathlib import Path

import streamlit as st
from question_processor import process_question


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# 2. PROJECT PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

DOCUMENT_PATH = (
    BASE_DIR / "documents" / "msruas-examination-regulations.pdf"
)

EXTRACTED_DATA_PATH = (
    BASE_DIR / "knowledge_base" / "extracted_data.json"
)

KNOWLEDGE_BASE_PATH = (
    BASE_DIR / "knowledge_base" / "knowledge_base.json"
)


# =========================================================
# 3. CUSTOM CSS - PROFESSIONAL ENTERPRISE THEME
# =========================================================

st.markdown(
    """
    <style>

    .stApp {
        background: #f3f6fb;
        color: #172033;
    }

    [data-testid="stHeader"] {
        background: rgba(243, 246, 251, 0.96);
    }

    [data-testid="stSidebar"] {
        background: #101b2b !important;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {
        color: #dce6f2 !important;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: white !important;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        background: #19283c;
        border-radius: 9px;
        padding: 9px 11px;
        margin-bottom: 6px;
    }

    .main-heading {
        color: #142238 !important;
        font-size: 35px;
        font-weight: 800;
        letter-spacing: -0.8px;
        margin-bottom: 4px;
    }

    .sub-heading {
        color: #52647b !important;
        font-size: 16px;
        margin: 7px 0 24px 0;
    }

    .hero-card {
        background: linear-gradient(120deg, #142238, #21536a);
        padding: 30px;
        border-radius: 18px;
        margin: 12px 0 24px 0;
        box-shadow: 0 8px 25px rgba(20, 34, 56, 0.12);
    }

    .hero-tag {
        color: #75e5c0 !important;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .hero-title {
        color: white !important;
        font-size: 32px;
        font-weight: 800;
        margin-top: 10px;
    }

    .hero-description {
        color: #e1eaf4 !important;
        font-size: 15px;
        line-height: 1.7;
        margin-top: 8px;
    }

    .answer-card {
        background: white;
        border: 1px solid #dce5ef;
        border-left: 5px solid #087f5b;
        border-radius: 12px;
        padding: 22px;
        margin-top: 12px;
        color: #25364d !important;
        line-height: 1.8;
        box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
    }

    .answer-card p {
        color: #25364d !important;
    }

    .source-info {
        background: #e7f4ff;
        color: #075985 !important;
        border: 1px solid #bfdbfe;
        padding: 13px 17px;
        border-radius: 9px;
        font-weight: 700;
        margin-top: 14px;
    }

    .stApp h1,
    .stApp h2,
    .stApp h3 {
        color: #172033 !important;
    }

    .stApp p,
    .stApp label,
    .stApp li {
        color: #334155;
    }

    .stTextInput label,
    .stTextArea label,
    .stSelectbox label {
        color: #25364d !important;
        font-weight: 650 !important;
    }

    .stTextArea textarea,
    .stTextInput input {
        background: white !important;
        color: #172033 !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 10px !important;
        font-size: 15px !important;
    }

    .stTextArea textarea::placeholder,
    .stTextInput input::placeholder {
        color: #718096 !important;
        opacity: 1 !important;
    }

    .stSelectbox div[data-baseweb="select"] {
        background: white !important;
        border-radius: 10px !important;
    }

    .stSelectbox div[data-baseweb="select"] * {
        color: #172033 !important;
    }

    div.stButton > button,
    div.stDownloadButton > button {
        background: #087f5b !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        min-height: 43px;
        font-weight: 700 !important;
    }

    div.stButton > button p,
    div.stDownloadButton > button p {
        color: white !important;
    }

    div.stButton > button:hover,
    div.stDownloadButton > button:hover {
        background: #066b4d !important;
    }

    div[data-testid="stMetric"] {
        background: white !important;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 17px;
    }

    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] label p {
        color: #52647b !important;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #142238 !important;
    }

    div[data-testid="stExpander"] {
        background: white !important;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
    }

    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p {
        color: #172033 !important;
    }

    hr {
        border-color: #dce5ef;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# 4. LOAD JSON FILES
# =========================================================

@st.cache_data
def load_json(file_path_string):

    file_path = Path(file_path_string)

    try:
        if not file_path.exists():
            return {}

        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


knowledge_base = load_json(str(KNOWLEDGE_BASE_PATH))
extracted_data = load_json(str(EXTRACTED_DATA_PATH))


# =========================================================
# 5. KNOWLEDGE BASE RECORD EXTRACTION
# =========================================================

def get_knowledge_records(data):

    records = []

    if not isinstance(data, dict):
        data = {"knowledge": data}

    categories = [
        "facts",
        "entities",
        "relationships",
        "rules"
    ]

    found_category_lists = False

    for category in categories:

        category_data = data.get(category)

        if isinstance(category_data, list):

            found_category_lists = True

            for index, item in enumerate(category_data):

                if isinstance(item, dict):

                    topic = (
                        item.get("topic")
                        or item.get("name")
                        or item.get("subject")
                        or item.get("title")
                        or f"{category.title()} {index + 1}"
                    )

                    record_id = item.get(
                        "id",
                        f"{category}_{index + 1}"
                    )

                    knowledge = json.dumps(
                        item,
                        ensure_ascii=False,
                        indent=2
                    )

                else:

                    topic = f"{category.title()} {index + 1}"
                    record_id = f"{category}_{index + 1}"
                    knowledge = str(item)

                records.append({
                    "Category": category.title(),
                    "Record ID": str(record_id),
                    "Topic": str(topic),
                    "Knowledge": knowledge
                })

    if found_category_lists:
        return records

    # Generic fallback

    for key, value in data.items():

        if isinstance(value, list):

            for index, item in enumerate(value):

                if isinstance(item, dict):

                    topic = (
                        item.get("topic")
                        or item.get("name")
                        or item.get("title")
                        or f"{key.title()} {index + 1}"
                    )

                    knowledge = json.dumps(
                        item,
                        ensure_ascii=False,
                        indent=2
                    )

                else:

                    topic = f"{key.title()} {index + 1}"
                    knowledge = str(item)

                records.append({
                    "Category": str(key).title(),
                    "Record ID": f"{key}_{index + 1}",
                    "Topic": str(topic),
                    "Knowledge": knowledge
                })

        elif isinstance(value, dict):

            records.append({
                "Category": str(key).title(),
                "Record ID": str(key),
                "Topic": str(key).title(),
                "Knowledge": json.dumps(
                    value,
                    ensure_ascii=False,
                    indent=2
                )
            })

        elif value is not None:

            records.append({
                "Category": "General",
                "Record ID": str(key),
                "Topic": str(key),
                "Knowledge": str(value)
            })

    return records


knowledge_records = get_knowledge_records(knowledge_base)


# =========================================================
# 6. QUESTION ANSWER FUNCTION
# =========================================================

def get_question_results(question):

    try:

        results = process_question(question)

        if not results:

            return (
                None,
                "Sorry, I could not find a relevant answer.",
                "Not available"
            )

        if isinstance(results, list):

            first_result = results[0]

        elif isinstance(results, dict):

            first_result = results

        else:

            return (
                None,
                str(results),
                "Not available"
            )

        if isinstance(first_result, dict):

            answer = first_result.get(
                "answer",
                "No answer was generated."
            )

            page = first_result.get(
                "page",
                "Not available"
            )

        else:

            answer = str(first_result)
            page = "Not available"

        return results, str(answer), str(page)

    except Exception as error:

        return (
            None,
            f"An error occurred: {error}",
            "Not available"
        )


# =========================================================
# 7. SESSION STATE
# =========================================================

if "test_history" not in st.session_state:
    st.session_state.test_history = []

if "main_question" not in st.session_state:
    st.session_state.main_question = ""


def set_sample_question(question):

    st.session_state.main_question = question


# =========================================================
# 8. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center; padding:20px 5px;">
            <div style="font-size:42px;">🧠</div>
            <h2 style="color:white; margin-bottom:0;">
                DocuMind AI
            </h2>
            <p style="color:#9fb2c9;">
                Intelligent Document Assistant
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Select Page",
        [
            "Question Answering",
            "Knowledge Base",
            "System Evaluation",
            "Document Details"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Project Information")

    st.caption("AI-Based Document Question Answering System")

    st.caption("Source: MSRUAS Examination Regulations-2023")

    st.caption("Developed using Python and Streamlit")


# =========================================================
# PAGE 1: QUESTION ANSWERING
# =========================================================

if page == "Question Answering":

    st.markdown(
        '<div class="main-heading">Question Answering</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">'
        'Ask questions and get answers from your document.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-tag">WELCOME TO DOCUMIND AI</div>
            <div class="hero-title">
                Ask. Explore. Understand.
            </div>
            <div class="hero-description">
                Your intelligent document assistant.
                Ask questions about the MSRUAS Examination
                Regulations-2023 and get relevant answers
                with source page references.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Ask Your Question")

    sample_questions = [
        "What are the eligibility criteria for examinations?",
        "What is an Admission Ticket?",
        "How can I download my Admission Ticket?",
        "What are the requirements for supplementary examinations?",
        "What should a student carry to the examination hall?"
    ]

    st.selectbox(
        "Choose a sample question",
        ["Select a sample question"] + sample_questions,
        key="sample_question",
        on_change=lambda: set_sample_question(
            st.session_state.sample_question
            if st.session_state.sample_question
            != "Select a sample question"
            else ""
        )
    )

    question = st.text_area(
        "Enter your question",
        placeholder="Example: What are the eligibility criteria?",
        height=110,
        key="main_question"
    )

    ask_button = st.button(
        "🔍 Get Answer",
        use_container_width=True
    )

    if ask_button:

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            with st.spinner("Searching the knowledge base..."):

                results, answer, source_page = get_question_results(
                    question.strip()
                )

            st.markdown("### Answer")

            safe_answer = html.escape(answer)

            st.markdown(
                f"""
                <div class="answer-card">
                    <p>{safe_answer}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class="source-info">
                    📄 Source PDF Page: {html.escape(source_page)}
                </div>
                """,
                unsafe_allow_html=True
            )

            if results is None:
                st.info("Try asking your question using different words.")

            with st.expander("View Answer Details"):

                st.write("**Your Question:**")
                st.write(question)

                st.write("**Retrieved Answer:**")
                st.write(answer)

                st.write("**Source Page:**")
                st.write(source_page)


    st.divider()

    st.markdown("### Suggested Questions")

    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "Eligibility Criteria",
            use_container_width=True,
            on_click=set_sample_question,
            args=(sample_questions[0],)
        )

        st.button(
            "Admission Ticket",
            use_container_width=True,
            on_click=set_sample_question,
            args=(sample_questions[1],)
        )

        st.button(
            "Download Admission Ticket",
            use_container_width=True,
            on_click=set_sample_question,
            args=(sample_questions[2],)
        )

    with col2:

        st.button(
            "Supplementary Examinations",
            use_container_width=True,
            on_click=set_sample_question,
            args=(sample_questions[3],)
        )

        st.button(
            "Examination Hall Requirements",
            use_container_width=True,
            on_click=set_sample_question,
            args=(sample_questions[4],)
        )


# =========================================================
# PAGE 2: KNOWLEDGE BASE
# =========================================================

elif page == "Knowledge Base":

    st.markdown(
        '<div class="main-heading">Knowledge Base Explorer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">'
        'Explore the information extracted from the source document.'
        '</div>',
        unsafe_allow_html=True
    )

    if not knowledge_base:

        st.warning(
            "Knowledge base not found. "
            "Please run your knowledge base builder first."
        )

    else:

        st.markdown("### Knowledge Base Overview")

        category_counts = {}

        for record in knowledge_records:

            category = record["Category"]

            category_counts[category] = (
                category_counts.get(category, 0) + 1
            )

        total_records = len(knowledge_records)

        st.metric(
            "Total Knowledge Records",
            total_records
        )

        cols = st.columns(4)

        preferred_categories = [
            "Facts",
            "Entities",
            "Relationships",
            "Rules"
        ]

        for index, category in enumerate(preferred_categories):

            with cols[index]:

                st.metric(
                    category,
                    category_counts.get(category, 0)
                )

        st.divider()

        st.markdown("### Search Knowledge")

        search_text = st.text_input(
            "Search records",
            placeholder="Enter a keyword or topic..."
        )

        category_options = [
            "All Categories"
        ] + sorted(category_counts.keys())

        selected_category = st.selectbox(
            "Filter by category",
            category_options
        )

        filtered_records = knowledge_records

        if selected_category != "All Categories":

            filtered_records = [
                record
                for record in filtered_records
                if record["Category"] == selected_category
            ]

        if search_text:

            filtered_records = [
                record
                for record in filtered_records
                if search_text.lower() in (
                    record["Category"]
                    + " "
                    + record["Topic"]
                    + " "
                    + record["Knowledge"]
                ).lower()
            ]

        st.write(
            f"Displaying {len(filtered_records)} knowledge records"
        )

        if filtered_records:

            for index, record in enumerate(filtered_records):

                with st.expander(
                    f"{index + 1}. {record['Topic']} "
                    f"({record['Category']})"
                ):

                    st.write(
                        "**Record ID:**",
                        record["Record ID"]
                    )

                    st.write(
                        "**Category:**",
                        record["Category"]
                    )

                    st.write("**Knowledge:**")

                    st.code(
                        record["Knowledge"],
                        language="json"
                    )

        else:

            st.info("No matching knowledge records found.")

        st.divider()

        with st.expander("View Complete Knowledge Base JSON"):

            st.json(knowledge_base)

        with st.expander("View Extracted Document Data"):

            st.json(extracted_data)

        st.download_button(
            "Download Knowledge Base JSON",
            data=json.dumps(
                knowledge_base,
                indent=4,
                ensure_ascii=False
            ),
            file_name="knowledge_base.json",
            mime="application/json"
        )


# =========================================================
# PAGE 3: SYSTEM EVALUATION
# =========================================================

elif page == "System Evaluation":

    st.markdown(
        '<div class="main-heading">System Evaluation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">'
        'Execute test cases and monitor system performance.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Execute a Test Case")

    test_question = st.text_area(
        "Test Question",
        placeholder="Example: What are the eligibility criteria?",
        key="evaluation_question"
    )

    expected_keywords = st.text_input(
        "Expected Keywords (comma separated)",
        placeholder="attendance, CE marks, fees",
        key="evaluation_keywords"
    )

    col1, col2 = st.columns(2)

    with col1:

        run_test = st.button(
            "Run Test",
            use_container_width=True
        )

    with col2:

        reset_tests = st.button(
            "Reset Test History",
            use_container_width=True
        )

    if reset_tests:

        st.session_state.test_history = []
        st.rerun()

    if run_test:

        if not test_question.strip():

            st.warning("Please enter a test question.")

        elif not expected_keywords.strip():

            st.warning("Please enter expected keywords.")

        else:

            with st.spinner("Executing test..."):

                results, answer, source_page = get_question_results(
                    test_question.strip()
                )

            keywords = [
                word.strip()
                for word in expected_keywords.split(",")
                if word.strip()
            ]

            answer_lower = answer.lower()

            matched_keywords = [
                word
                for word in keywords
                if word.lower() in answer_lower
            ]

            missing_keywords = [
                word
                for word in keywords
                if word.lower() not in answer_lower
            ]

            passed = (
                results is not None
                and not missing_keywords
            )

            test_record = {
                "Test ID": len(
                    st.session_state.test_history
                ) + 1,

                "Question": test_question.strip(),

                "Status": "PASS" if passed else "FAIL",

                "Expected Keywords": ", ".join(keywords),

                "Matched Keywords": ", ".join(
                    matched_keywords
                ),

                "Missing Keywords": ", ".join(
                    missing_keywords
                ),

                "Source Page": source_page,

                "Answer": answer
            }

            st.session_state.test_history.append(
                test_record
            )

            st.markdown("### Latest Test Result")

            if passed:

                st.success(
                    "PASS - All expected keywords were found."
                )

            else:

                st.error(
                    "FAIL - One or more expected keywords were missing."
                )

            st.write("**Retrieved Answer:**")
            st.write(answer)

            st.write(
                "**Matched Keywords:**",
                ", ".join(matched_keywords) or "None"
            )

            st.write(
                "**Missing Keywords:**",
                ", ".join(missing_keywords) or "None"
            )

            st.write(
                "**Source PDF Page:**",
                source_page
            )

    st.divider()

    st.markdown("### Evaluation Summary")

    history = st.session_state.test_history

    total_tests = len(history)

    passed_tests = sum(
        1
        for test in history
        if test["Status"] == "PASS"
    )

    failed_tests = total_tests - passed_tests

    pass_rate = (
        (passed_tests / total_tests) * 100
        if total_tests > 0
        else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tests", total_tests)

    col2.metric("Passed Tests", passed_tests)

    col3.metric("Failed Tests", failed_tests)

    col4.metric(
        "Pass Percentage",
        f"{pass_rate:.2f}%"
    )

    st.progress(
        pass_rate / 100 if total_tests > 0 else 0
    )

    st.caption(
        "Counts are based on tests executed during the current "
        "Streamlit session. PASS/FAIL is determined by expected "
        "keyword matching, not semantic accuracy."
    )

    st.divider()

    st.markdown("### Test History")

    if history:

        display_history = [
            {
                "Test ID": test["Test ID"],
                "Question": test["Question"],
                "Status": test["Status"],
                "Matched Keywords": test["Matched Keywords"],
                "Missing Keywords": test["Missing Keywords"],
                "Source Page": test["Source Page"]
            }
            for test in history
        ]

        # Streamlit table - no Pandas required
        st.table(display_history)

        with st.expander("View Complete Test Details"):

            for test in history:

                st.markdown(
                    f"### Test {test['Test ID']} - "
                    f"{test['Status']}"
                )

                st.write(
                    "**Question:**",
                    test["Question"]
                )

                st.write(
                    "**Expected Keywords:**",
                    test["Expected Keywords"]
                )

                st.write(
                    "**Matched Keywords:**",
                    test["Matched Keywords"]
                )

                st.write(
                    "**Missing Keywords:**",
                    test["Missing Keywords"]
                )

                st.write(
                    "**Answer:**",
                    test["Answer"]
                )

                st.write(
                    "**Source Page:**",
                    test["Source Page"]
                )

                st.divider()

        st.download_button(
            "Download Evaluation Results",
            data=json.dumps(
                history,
                indent=4,
                ensure_ascii=False
            ),
            file_name="evaluation_results.json",
            mime="application/json"
        )

    else:

        st.info(
            "No tests executed yet. Enter a test question "
            "and click Run Test."
        )


# =========================================================
# PAGE 4: DOCUMENT DETAILS
# =========================================================

elif page == "Document Details":

    st.markdown(
        '<div class="main-heading">Document Details</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">'
        'Information about the source document used by DocuMind AI.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Source Document")

    if DOCUMENT_PATH.exists():

        st.success(
            "Source document successfully located."
        )

        st.write(
            "**Document Name:**",
            DOCUMENT_PATH.name
        )

        st.write("**Document Type:** PDF")

        st.write("**Document Location:**")

        st.code(str(DOCUMENT_PATH))

        size_mb = (
            DOCUMENT_PATH.stat().st_size
            / (1024 * 1024)
        )

        st.write(
            f"**Document Size:** {size_mb:.2f} MB"
        )

        with DOCUMENT_PATH.open("rb") as pdf_file:

            st.download_button(
                "Download Source PDF",
                data=pdf_file,
                file_name=DOCUMENT_PATH.name,
                mime="application/pdf"
            )

    else:

        st.error(
            "Source PDF not found. Check your documents folder."
        )

    st.divider()

    st.markdown("### Project Information")

    st.write("**Project Name:** DocuMind AI")

    st.write(
        "**Project Title:** AI-Based Document Question "
        "Answering System"
    )

    st.write(
        "**Source Document:** MSRUAS Examination Regulations-2023"
    )

    st.write("**Programming Language:** Python")

    st.write("**Document Processing:** PyMuPDF")

    st.write("**User Interface:** Streamlit")

    st.write("**Knowledge Storage:** JSON")

    st.write(
        "**Retrieval Method:** Keyword Matching and "
        "Rule-Based Retrieval"
    )

    st.divider()

    st.markdown("### System Components")

    components = [
        "Document Processor",
        "Knowledge Base Builder",
        "Question Processor",
        "Answer Generator",
        "System Evaluation",
        "Streamlit Web Interface"
    ]

    for component in components:

        st.write(f"✓ {component}")

    st.divider()

    st.caption("DocuMind AI | Academic Project")
