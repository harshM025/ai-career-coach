import json
import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# Load chunks
with open("data/chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

print("Chunks loaded:", len(chunks))


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Extract texts
texts = [chunk["text"] for chunk in chunks]


# Create embeddings
embeddings = model.encode(texts)

embeddings = np.array(embeddings).astype("float32")

print("Embeddings created:", embeddings.shape)


# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("Vectors stored in FAISS:", index.ntotal)


# Save FAISS index
os.makedirs("data", exist_ok=True)

faiss.write_index(index, "data/faiss_index")


# Save metadata
metadata = chunks

with open("data/metadata.json", "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=4)


print("Vector database created successfully!")