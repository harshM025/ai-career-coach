from generator.llm_engine import generate_response
from retrieval.retriever import retrieve_chunks


def generate_quiz(topic):

    chunks = retrieve_chunks(topic)

    context = ""

    for chunk in chunks[:3]:
        context += chunk["text"] + "\n"

    task_prompt = f"""
You are a computer science tutor.

Generate a quiz on the topic: {topic}

Generate exactly 8 multiple choice questions.

Use this EXACT format:

Question: What is encapsulation?
A) option
B) option
C) option
D) option
Correct Answer: A
Explanation: short explanation

Do not add introductions or extra text.
Return only questions.
"""

    response = generate_response(context, task_prompt)

    return response