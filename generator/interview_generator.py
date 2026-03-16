from generator.llm_engine import generate_response


INTERVIEW_PROMPT = """
Generate technical interview questions.

Provide:

Beginner questions
Intermediate questions
Advanced questions

Include answers.
"""


def generate_interview_questions(topic):

    return generate_response(topic, INTERVIEW_PROMPT)


if __name__ == "__main__":

    topic = input("Enter topic: ")

    result = generate_interview_questions(topic)

    print("\nINTERVIEW QUESTIONS\n")

    print(result)