import json

from generator.revision_generator import generate_revision
from generator.flashcard_generator import generate_flashcards
from generator.interview_generator import generate_interview_questions
from generator.quiz_generator import run_quiz
from generator.llm_engine import reset_memory


def view_scores():

    try:
        with open("data/quiz_scores.json", "r") as f:
            scores = json.load(f)

        print("\nQUIZ HISTORY\n")

        for s in scores:
            print(f"Topic: {s['topic']} | Score: {s['score']}/{s['total']}")

    except:
        print("\nNo quiz history found.\n")
    

def main():

    while True:

        print("\n==============================")
        print("AI STUDY ASSISTANT")
        print("==============================")

        print("1 Revision Generator")
        print("2 Flashcards")
        print("3 Interview Questions")
        print("4 Quiz")
        print("5 View Quiz Scores")
        print("6 Exit")
        print("7 Reset Conversation Memory")

        choice = input("\nChoose option: ")

        if choice == "1":

            topic = input("\nEnter topic: ")

            result = generate_revision(topic)

            print("\n===== REVISION NOTES =====\n")
            print(result)

        elif choice == "2":

            topic = input("\nEnter topic: ")

            result = generate_flashcards(topic)

            print("\n===== FLASHCARDS =====\n")
            print(result)

        elif choice == "3":

            topic = input("\nEnter topic: ")

            result = generate_interview_questions(topic)

            print("\n===== INTERVIEW QUESTIONS =====\n")
            print(result)

        elif choice == "4":

            topic = input("\nEnter topic: ")

            run_quiz(topic)

        elif choice == "5":

            view_scores()

        elif choice == "6":

            print("\nGoodbye!\n")
            break

        elif choice == "7":

            reset_memory()
            print("\nConversation memory cleared.\n")

        else:

            print("\nInvalid option\n")


if __name__ == "__main__":

    main()