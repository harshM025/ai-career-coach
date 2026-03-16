from generator.llm_engine import generate_response


FLASHCARD_PROMPT = """
Create flashcards for quick revision.

Generate 5 flashcards.

Format:

Flashcard 1
Q:
A:

Flashcard 2
Q:
A:
"""


def generate_flashcards(topic):

    return generate_response(topic, FLASHCARD_PROMPT)


if __name__ == "__main__":

    topic = input("Enter topic: ")

    result = generate_flashcards(topic)

    print("\nFLASHCARDS\n")

    print(result)