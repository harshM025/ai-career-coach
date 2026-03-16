import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer, CrossEncoder


# Load FAISS index
index = faiss.read_index("data/faiss_index")


# Load metadata (chunk data)
with open("data/metadata.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)


# Load original articles (for code examples)
with open("data/knowledge_base.json", "r", encoding="utf-8") as f:
    knowledge_base = json.load(f)


# Embedding model
embed_model = SentenceTransformer("all-MiniLM-L6-v2")


# Re-ranking model
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def get_code_examples(topic):
    """
    Retrieve code examples for the given topic
    """

    for article in knowledge_base:
        if article["topic"] == topic:
            return article.get("code_examples", [])

    return []


def retrieve_chunks(query, max_chunks=8, threshold=0.6):
    """
    Retrieve relevant chunks using
    vector search + reranking + threshold filtering
    """

    # Convert query to embedding
    query_vector = embed_model.encode([query])
    query_vector = np.array(query_vector).astype("float32")

    # Step 1: vector search (retrieve many candidates)
    distances, indices = index.search(query_vector, 30)

    candidates = [metadata[idx] for idx in indices[0]]

    texts = [c["text"] for c in candidates]

    # Step 2: reranking
    pairs = [(query, text) for text in texts]

    scores = reranker.predict(pairs)

    ranked = sorted(
        zip(scores, candidates),
        key=lambda x: x[0],
        reverse=True
    )

    # Step 3: threshold filtering
    results = []

    for score, chunk in ranked:

        if score < threshold:
            continue

        results.append(chunk)

        if len(results) == max_chunks:
            break

    return results


if __name__ == "__main__":

    query = input("Enter query: ")

    results = retrieve_chunks(query)

    print("\nTop Relevant Chunks:\n")

    for r in results:

        print("Topic:", r["topic"])
        print("Text:", r["text"])
        # Fetch code examples
        codes = get_code_examples(r["topic"])

        if codes:
            print("\nCode Example:")
            print(codes[0])

        print("-"*50)