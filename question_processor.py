
import json
import re
import os

DATA_FILE = "knowledge_base/extracted_data.json"


# 1. Load extracted PDF data
def load_data():
    if not os.path.exists(DATA_FILE):
        print("Error: Extracted data file not found!")
        print("Please run document_processor.py first.")
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# 2. Clean extracted text
def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()


# 3. Extract a section using its beginning and ending phrases
def extract_section(pages, start_phrase, end_phrase, topic):

    for page in pages:
        content = clean_text(page.get("content", ""))
        lower_content = content.lower()

        start = lower_content.find(start_phrase.lower())

        if start == -1:
            continue

        end = lower_content.find(end_phrase.lower(), start)

        if end == -1:
            answer = content[start:]
        else:
            answer = content[start:end]

        return [{
            "topic": topic,
            "answer": answer.strip(),
            "page": page.get("page_number", "Unknown")
        }]

    return []


# 4. Process user questions
def process_question(question):

    pages = load_data()

    if not pages:
        return []

    question = question.lower().strip()

    # --------------------------------
    # ELIGIBILITY QUESTIONS
    # --------------------------------

    if "eligibility" in question:

        results = extract_section(
            pages,
            "a candidate must fulfill all the criteria",
            "3.4 admission ticket",
            "Eligibility"
        )

        if results:
            return results

        # Fallback if section heading is not present
        for page in pages:
            text = clean_text(page.get("content", ""))

            if (
                "minimum attendance percentage" in text.lower()
                and "minimum ce marks" in text.lower()
                and "paid the fees" in text.lower()
            ):
                start = text.lower().find(
                    "a candidate must fulfill"
                )

                if start != -1:
                    return [{
                        "topic": "Eligibility",
                        "answer": text[start:],
                        "page": page.get("page_number", "Unknown")
                    }]

    # --------------------------------
    # ADMISSION TICKET QUESTIONS
    # --------------------------------

    if "admission ticket" in question:

        results = extract_section(
            pages,
            "all candidates who have registered for a semester end examination",
            "3.5 examination duties",
            "Admission Ticket"
        )

        if results:
            return results

        # Fallback for different PDF text formatting
        for page in pages:
            text = clean_text(page.get("content", ""))
            lower_text = text.lower()

            start = lower_text.find(
                "the admission ticket will show the list of courses"
            )

            if start != -1:
                return [{
                    "topic": "Admission Ticket",
                    "answer": text[start:],
                    "page": page.get("page_number", "Unknown")
                }]

    # --------------------------------
    # GENERAL KEYWORD SEARCH
    # --------------------------------

    stop_words = {
        "what", "are", "is", "the", "a", "an",
        "to", "for", "of", "in", "on", "can",
        "how", "do", "does", "who", "which",
        "and", "their", "they", "candidate"
    }

    question_words = set(
        re.findall(r"[a-z]+", question)
    )

    question_words -= stop_words

    results = []

    for page in pages:

        content = clean_text(page.get("content", ""))
        content_words = set(
            re.findall(r"[a-z]+", content.lower())
        )

        score = len(question_words.intersection(content_words))

        if score >= 2:
            results.append({
                "topic": "General",
                "answer": content,
                "page": page.get("page_number", "Unknown"),
                "score": score
            })

    results.sort(
        key=lambda item: item.get("score", 0),
        reverse=True
    )

    return results[:3]


# 5. Run question processor independently
if __name__ == "__main__":

    print("\n======================================")
    print(" AI DOCUMENT QUESTION ANSWERING SYSTEM")
    print("======================================")

    question = input("\nEnter your question: ")

    answers = process_question(question)

    if answers:

        print("\nRetrieved Answer:\n")

        for result in answers:

            print("Topic:", result["topic"])
            print("Answer:", result["answer"])
            print("Page:", result["page"])
            print("--------------------------------------")

    else:
        print("\nSorry, no relevant answer was found.")
