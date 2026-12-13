
from answer_generator import generate_answer
from evaluation import evaluate_system


def main():
    while True:
        print("\n===================================")
        print(" AI DOCUMENT QUESTION ANSWERING")
        print("===================================")
        print("1. Ask a Question")
        print("2. Evaluate System")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            question = input("\nEnter your question: ")
            answer = generate_answer(question)
            print("\n", answer)

        elif choice == "2":
            evaluate_system()

        elif choice == "3":
            print("\nThank you for using the system!")
            break

        else:
            print("\nInvalid choice. Try again.")


if __name__ == "__main__":
    main()
