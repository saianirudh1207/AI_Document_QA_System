
from question_processor import process_question


def generate_answer(question):
    results = process_question(question)

    if not results:
        return "Sorry, no relevant answer was found."

    result = results[0]

    return (
        "\nAnswer:\n"
        + result["answer"].strip()
        + "\n\nSource Page: "
        + str(result.get("page", "Unknown"))
    )


if __name__ == "__main__":
    print("\nAI DOCUMENT QUESTION ANSWERING SYSTEM")
    print("--------------------------------------")

    question = input("\nEnter your question: ")

    print(generate_answer(question))
