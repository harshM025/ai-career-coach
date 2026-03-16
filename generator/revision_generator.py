from groq import Groq

from retrieval.retriever import retrieve_chunks, get_code_examples
from dotenv import load_dotenv
import os


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_revision(query):

    chunks = retrieve_chunks(query)

    context = ""

    for chunk in chunks[:3]:

        context += f"\nTopic: {chunk['topic']}\n"
        context += chunk["text"] + "\n"

        codes = get_code_examples(chunk["topic"])

        if codes:
            context += "\nCode Example:\n"
            context += codes[0] + "\n"

        context += "\n-----------------\n"

    prompt = f"""
You are a computer science tutor.

Generate concise revision notes.

Topic: {query}

Context:
{context}

Structure:

1. Concept Overview
2. Key Points
3. Explanation
4. Code Example
5. Interview Tips
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a helpful CS tutor."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=500
    )

    return completion.choices[0].message.content


if __name__ == "__main__":

    query = input("Enter topic to revise: ")

    revision = generate_revision(query)

    print("\n===== 10 MINUTE REVISION =====\n")

    print(revision)