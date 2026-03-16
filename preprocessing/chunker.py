import json
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Load knowledge base
with open("data/knowledge_base.json", "r", encoding="utf-8") as f:
    articles = json.load(f)


# Create text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)


chunks = []


# Process each article
for article in articles:

    content = article["content"]

    split_texts = splitter.split_text(content)

    for chunk in split_texts:

        chunks.append({
            "text": chunk,
            "subject": article["subject"],
            "topic": article["topic"],
            "source": article["source"]
        })


# Save chunks
with open("data/chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=4)


print("Articles loaded:", len(articles))
print("Chunks created:", len(chunks))