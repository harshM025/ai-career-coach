from groq import Groq
from retrieval.retriever import retrieve_chunks, get_code_examples
from dotenv import load_dotenv
import os

load_dotenv
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# conversation memory
conversation_history = []


def build_context(query):

    chunks = retrieve_chunks(query)

    context = ""

    for chunk in chunks[:5]:

        context += f"\nTopic: {chunk['topic']}\n"
        context += chunk["text"] + "\n"

        codes = get_code_examples(chunk["topic"])

        if codes:
            context += "\nCode Example:\n"
            context += codes[0] + "\n"

        context += "\n-------------------\n"

    return context


def generate_response(query, task_prompt):

    global conversation_history

    context = build_context(query)

    prompt = f"""
{task_prompt}

Topic: {query}

Context:
{context}
"""

    # build messages with memory
    messages = [
        {"role": "system", "content": "You are a helpful computer science tutor."}
    ]

    # add past conversation
    messages.extend(conversation_history)

    # add current question
    messages.append({"role": "user", "content": prompt})

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages,
        temperature=0.6,
        max_tokens=600
    )

    answer = completion.choices[0].message.content

    # update conversation memory
    conversation_history.append({"role": "user", "content": query})
    conversation_history.append({"role": "assistant", "content": answer})

    return answer


def reset_memory():

    global conversation_history

    conversation_history = []