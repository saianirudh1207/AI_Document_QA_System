
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from question_processor import process_question


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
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
# 3. PROFESSIONAL ENTERPRISE CSS
# =========================================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background-color: #f5f7fa;
    color: #17212b;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #17212b !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #e2e8f0 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
}

/* MAIN HEADINGS */

.main-heading {
    font-size: 32px;
    font-weight: 750;
    color: #17212b !important;
    margin-bottom: 5px;
}

.sub-heading {
    font-size: 15px;
    color: #64748b !important;
    margin-bottom: 25px;
}

.stApp h1,
.stApp h2,
.stApp h3 {
    color: #17212b !important;
}

/* GENERAL TEXT */

.stApp p,
.stApp label,
.stApp li {
    color: #334155;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background-color: #ffffff !important;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 18px;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] label p {
    color: #475569 !important;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #17212b !important;
}

/* TEXT INPUT */

.stTextInput label,
.stTextArea label,
.stSelectbox label {
    color: #334155 !important;
}

.stTextInput input,
.stTextArea textarea {
    background-color: #ffffff !important;
    color: #17212b !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 7px;
}

/* BUTTONS */

div.stButton > button {
    background-color: #087f5b !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 7px;
    padding: 10px 18px;
    font-weight: 600;
}

div.stButton > button p {
    color: #ffffff !important;
}

div.stButton > button:hover {
    background-color: #066b4d !important;
}

/* SUCCESS MESSAGES */

div[data-testid="stAlert"][kind="success"] {
    background-color: #dcfce7 !important;
    border: 1px solid #86efac !important;
}

div[data-testid="stAlert"][kind="success"] p,
div[data-testid="stAlert"][kind="success"] span {
    color: #166534 !important;
}

/* INFORMATION MESSAGES */

div[data-testid="stAlert"][kind="info"] {
    background-color: #dbeafe !important;
    border: 1px solid #93c5fd !important;
}

div[data-testid="stAlert"][kind="info"] p,
div[data-testid="stAlert"][kind="info"] span {
    color: #1e40af !important;
}

/* WARNING MESSAGES */

div[data-testid="stAlert"][kind="warning"] p {
    color: #92400e !important;
}

/* ERROR MESSAGES */

div[data-testid="stAlert"][kind="error"] p {
    color: #991b1b !important;
}

/* EXPANDERS */

div[data-testid="stExpander"] {
    background-color: #ffffff !important;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary p {
    color: #17212b !important;
}

/* SOURCE PAGE */

.source-info {
    background-color: #e0f2fe;
    color: #075985;
    padding: 14px 18px;
    border-radius: 8px;
    font-weight: 600;
    margin-top: 15px;
}

/* DIVIDERS */

hr {
    border-color: #dbe2ea;
}

/* DATAFRAME */

div[data-testid="stDataFrame"] {
    background-color: #ffffff;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. LOAD JSON FILES
# =========================================================

@st.cache_data
def load_json(file_path):

    try:

        if not file_path.exists():
            return {}

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


knowledge_base = load_json(KNOWLEDGE_BASE_PATH)

extracted_data = load_json(EXTRACTED_DATA_PATH)


# =========================================================
# 5. KNOWLEDGE BASE RECORDS
# =========================================================

def get_knowledge_records(data):

    records = []

    if not isinstance(data, dict):
        return records

    categories = [
        "facts",
        "entities",
        "relationships",
        "rules"
    ]

    for category in categories:

        category_data = data.get(category, [])

        if isinstance(category_data, list):

            for index, item in enumerate(category_data):

                if isinstance(item, dict):

                    topic = (
                        item.get("topic")
                        or item.get("name")
                        or item.get("subject")
                        or f"{category.title()} {index + 1}"
                    )

                    records.append({
                        "Category": category.title(),
                        "Record ID": item.get(
                            "id",
                            f"{category}_{index + 1}"
                        ),
                        "Topic": str(topic),
                        "Knowledge": json.dumps(
                            item,
                            ensure_ascii=False,
                            indent=2
                        )
                    })

                else:

                    records.append({
                        "Category": category.title(),
                        "Record ID": f"{category}_{index + 1}",
                        "Topic": f"{category.title()} {index + 1}",
                        "Knowledge": str(item)
                    })

    # Fallback for other JSON structures

    if not records:

        def extract_records(obj, path="Knowledge"):

            if isinstance(obj, dict):

                for key, value in obj.items():

                    if isinstance(value, (dict, list)):

                        extract_records(
                            value,
                            f"{path} / {key}"
                        )

                    elif value is not None:

                        records.append({
                            "Category": path,
                            "Record ID": str(len(records) + 1),
                            "Topic": str(key),
                            "Knowledge": str(value)
                        })

            elif isinstance(obj, list):

                for index, item in enumerate(obj):

                    extract_records(
                        item,
                        f"{path} / Item {index + 1}"
                    )

            elif obj is not None:

                records.append({
                    "Category": path,
                    "Record ID": str(len(records) + 1),
                    "Topic": path,
                    "Knowledge": str(obj)
                })

        extract_records(data)

    return records


knowledge_records = get_knowledge_records(knowledge_base)


# =========================================================
# 6. QUESTION PROCESSING
# =========================================================

def get_question_results(question):

    try:

        results = process_question(question)

        if not results:

            return (
                None,
                "No relevant information found.",
                "Not available"
            )

        if isinstance(results, dict):
            results = [results]

        if not isinstance(results, list):

            return (
                None,
                "Unexpected response format.",
                "Not available"
            )

        first_result = results[0]

        if isinstance(first_result, str):

            return (
                results,
                first_result,
                "Not available"
            )

        if not isinstance(first_result, dict):

            return (
                None,
                "Unexpected response format.",
                "Not available"
            )

        answer = (
            first_result.get("answer")
            or first_result.get("content")
            or first_result.get("text")
            or first_result.get("information")
            or "No answer available."
        )

        source_page = (
            first_result.get("page")
            or first_result.get("page_number")
            or first_result.get("source_page")
            or "Not available"
        )

        return results, str(answer), source_page

    except Exception as error:

        return (
            None,
            f"Error processing question: {error}",
            "Not available"
        )


# =========================================================
# 7. SESSION STATE
# =========================================================

if "test_history" not in st.session_state:
    st.session_state.test_history = []

if "main_question" not in st.session_state:
    st.session_state.main_question = ""


# =========================================================
# 8. SAMPLE QUESTIONS
# =========================================================

SAMPLE_QUESTIONS = [
    "Select a question",
    "What are the eligibility criteria for university examinations?",
    "What is an Admission Ticket?",
    "How can students download their Admission Ticket?",
    "What should students produce in the examination room?",
    "How do supplementary examination candidates register?"
]


def load_sample_question():

    selected = st.session_state.sample_question

    if selected != "Select a question":

        st.session_state.main_question = selected


# =========================================================
# 9. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("# 🧠 DocuMind AI")

    st.caption(
        "AI-Based Document Question Answering System"
    )

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Question Answering",
            "Knowledge Base",
            "System Evaluation",
            "Document Details"
        ]
    )

    st.divider()

    st.markdown("### System Status")

    if DOCUMENT_PATH.exists():
        st.success("Document Loaded")
    else:
        st.warning("Document Not Found")

    if extracted_data:
        st.success("Extracted Data Available")
    else:
        st.warning("Extracted Data Not Found")

    if knowledge_base:
        st.success("Knowledge Base Available")
    else:
        st.warning("Knowledge Base Not Found")

    st.divider()

    st.caption("DocuMind AI | Academic Project")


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
        'Ask questions and retrieve answers from the '
        'MSRUAS Examination Regulations-2023 document.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Ask Your Question")

    st.selectbox(
        "Choose a sample question",
        SAMPLE_QUESTIONS,
        key="sample_question",
        on_change=load_sample_question
    )

    question = st.text_area(
        "Enter your question",
        placeholder="Example: What are the eligibility criteria?",
        height=110,
        key="main_question"
    )

    if st.button("Get Answer", type="primary"):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            with st.spinner("Searching the knowledge base..."):

                results, answer, source_page = (
                    get_question_results(question.strip())
                )

            st.divider()

            st.markdown("### Retrieved Answer")

            if results:

                st.success("Relevant information found.")

                st.markdown(answer)

                st.markdown(
                    f'<div class="source-info">'
                    f'Source PDF Page: {source_page}'
                    f'</div>',
                    unsafe_allow_html=True
                )

                with st.expander("View Retrieval Details"):

                    for index, item in enumerate(results):

                        st.markdown(
                            f"**Result {index + 1}**"
                        )

                        if isinstance(item, dict):

                            st.write(
                                item.get(
                                    "answer",
                                    item.get(
                                        "content",
                                        item.get("text", "")
                                    )
                                )
                            )

                            st.write(
                                "Source Page:",
                                item.get(
                                    "page",
                                    item.get(
                                        "page_number",
                                        "Not available"
                                    )
                                )
                            )

                        else:

                            st.write(item)

                        st.divider()

            else:

                st.warning(answer)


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
        'Explore extracted document information and stored knowledge.'
        '</div>',
        unsafe_allow_html=True
    )

    # METRICS

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Knowledge Records",
        len(knowledge_records)
    )

    col2.metric(
        "Extracted Pages",
        len(extracted_data)
        if isinstance(extracted_data, (list, dict))
        else 0
    )

    col3.metric(
        "Document Status",
        "Available" if DOCUMENT_PATH.exists() else "Missing"
    )

    st.divider()

    # CATEGORY SUMMARY

    st.markdown("### Knowledge Categories")

    category_counts = {}

    for record in knowledge_records:

        category = record["Category"]

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    if category_counts:

        category_columns = st.columns(
            min(len(category_counts), 4)
        )

        for index, (category, count) in enumerate(
            category_counts.items()
        ):

            with category_columns[index % len(category_columns)]:

                st.metric(category, count)

    st.divider()

    # SEARCH

    st.markdown("### Search Knowledge")

    search_text = st.text_input(
        "Search for information",
        placeholder="Enter a keyword..."
    )

    category_options = [
        "All Categories"
    ] + list(category_counts.keys())

    selected_category = st.selectbox(
        "Filter by category",
        category_options
    )

    filtered_records = knowledge_records

    if selected_category != "All Categories":

        filtered_records = [
            record for record in filtered_records
            if record["Category"] == selected_category
        ]

    if search_text:

        filtered_records = [
            record for record in filtered_records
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

    # DISPLAY KNOWLEDGE

    if filtered_records:

        for index, record in enumerate(filtered_records):

            with st.expander(
                f"{index + 1}. {record['Topic']} "
                f"({record['Category']})"
            ):

                st.write("**Record ID:**", record["Record ID"])

                st.write("**Category:**", record["Category"])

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
        'Execute test cases and monitor actual system performance.'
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

                results, answer, source_page = (
                    get_question_results(test_question.strip())
                )

            keywords = [
                word.strip()
                for word in expected_keywords.split(",")
                if word.strip()
            ]

            answer_lower = answer.lower()

            matched_keywords = [
                word for word in keywords
                if word.lower() in answer_lower
            ]

            missing_keywords = [
                word for word in keywords
                if word.lower() not in answer_lower
            ]

            passed = (
                results is not None
                and len(missing_keywords) == 0
            )

            test_record = {

                "Test ID": len(st.session_state.test_history) + 1,

                "Question": test_question.strip(),

                "Status": "PASS" if passed else "FAIL",

                "Expected Keywords": ", ".join(keywords),

                "Matched Keywords": ", ".join(matched_keywords),

                "Missing Keywords": ", ".join(missing_keywords),

                "Source Page": source_page,

                "Answer": answer
            }

            st.session_state.test_history.append(test_record)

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

            st.write("**Source PDF Page:**", source_page)

    # EVALUATION SUMMARY

    st.divider()

    st.markdown("### Evaluation Summary")

    history = st.session_state.test_history

    total_tests = len(history)

    passed_tests = sum(
        1 for test in history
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
        "Counts are based on tests actually executed during "
        "the current Streamlit session. PASS/FAIL is based "
        "on expected keyword matching."
    )

    # TEST HISTORY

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

        st.dataframe(
            pd.DataFrame(display_history),
            use_container_width=True,
            hide_index=True
        )

        with st.expander("View Complete Test Details"):

            for test in history:

                st.markdown(
                    f"### Test {test['Test ID']} - {test['Status']}"
                )

                st.write("**Question:**", test["Question"])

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

                st.write("**Answer:**", test["Answer"])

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

        st.success("Source document successfully located.")

        st.write("**Document Name:**")

        st.write(DOCUMENT_PATH.name)

        st.write("**Document Type:** PDF")

        st.write("**Document Location:**")

        st.code(str(DOCUMENT_PATH))

        size_mb = (
            DOCUMENT_PATH.stat().st_size / (1024 * 1024)
        )

        st.write(f"**Document Size:** {size_mb:.2f} MB")

        with open(DOCUMENT_PATH, "rb") as pdf_file:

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
        "**Project Title:** AI-Based Document Question Answering System"
    )

    st.write(
        "**Source Document:** MSRUAS Examination Regulations-2023"
    )

    st.write("**Programming Language:** Python")

    st.write("**Document Processing:** PyMuPDF")

    st.write("**User Interface:** Streamlit")

    st.write("**Knowledge Storage:** JSON")

    st.write(
        "**Retrieval Method:** Keyword Matching and Rule-Based Retrieval"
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
