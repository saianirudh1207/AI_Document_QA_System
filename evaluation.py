
from question_processor import process_question

test_cases = [
    {
        "question": "What are the eligibility requirements for a candidate to appear in the University Examination?",
        "keywords": ["attendance", "CE marks", "fees"]
    },
    {
        "question": "What information is displayed on the Admission Ticket?",
        "keywords": ["courses", "eligible", "examination"]
    },
    {
        "question": "How can candidates download their Admission Tickets?",
        "keywords": ["ERP System", "download", "Admission Ticket"]
    },
    {
        "question": "How do candidates register for Supplementary Examinations?",
        "keywords": ["RUAS Portal", "prescribed fee"]
    },
    {
        "question": "What should candidates produce in the examination room?",
        "keywords": ["ID card", "Admission Ticket"]
    }
]


def evaluate_system():
    total = len(test_cases)
    passed = 0

    print("\nAI DOCUMENT QA SYSTEM - EVALUATION")
    print("-----------------------------------")

    for index, test in enumerate(test_cases, start=1):
        results = process_question(test["question"])

        answer = " ".join(
            result["answer"] for result in results
        ).lower()

        matched = sum(
            1 for keyword in test["keywords"]
            if keyword.lower() in answer
        )

        accuracy = (matched / len(test["keywords"])) * 100

        status = "PASS" if accuracy >= 60 else "FAIL"

        if status == "PASS":
            passed += 1

        print(f"\nTest Case {index}")
        print("Question:", test["question"])
        print("Keyword Match:", f"{accuracy:.2f}%")
        print("Status:", status)

    print("\n-----------------------------------")
    print("Total Test Cases:", total)
    print("Passed:", passed)
    print("Failed:", total - passed)
    print("Overall Pass Rate:", f"{(passed / total) * 100:.2f}%")


if __name__ == "__main__":
    evaluate_system()
