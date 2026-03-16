# AI Career Coach 🤖

AI Career Coach is a **Generative AI-powered learning assistant for Computer Science students**.

It helps learners quickly revise concepts, practice interviews, and test knowledge using **AI-generated quizzes and study tools**.

The system uses a **Retrieval-Augmented Generation (RAG)** pipeline built on a custom knowledge base.

---

## 🚀 Features

### 📚 Revision Assistant
Generate concise revision notes for technical topics.

### 🧠 Flashcards Generator
AI-generated flashcards for quick concept memorization.

### 💼 Interview Preparation
Generate technical interview questions for practice.

### 🎯 AI Quiz
- Multiple-choice questions
- Instant feedback
- Explanation for wrong answers
- Score tracking

### 📊 Quiz Analytics Dashboard
Track learning progress with:
- Score history
- Accuracy metrics
- Topic-wise performance

---

## 🧠 AI Architecture

The system uses a **Retrieval-Augmented Generation (RAG)** pipeline.

User Query
    │
    ▼
Retriever (FAISS)
    │
Relevant Knowledge Chunks
    │
    ▼
LLM (Groq API)
    │
Generated Response

This ensures answers are grounded in the knowledge base rather than purely hallucinated.

🛠️ Tech Stack
Component	Technology
Language	Python
UI	Streamlit
LLM	Groq API
Embeddings	Sentence Transformers
Vector Database	FAISS
Data Collection	BeautifulSoup Web Scraper
📂 Project Structure
ai-career-coach/
│
├── app/
│   └── app.py                # Streamlit UI
│
├── generator/
│   ├── llm_engine.py
│   ├── revision_generator.py
│   ├── flashcard_generator.py
│   ├── interview_generator.py
│   └── quiz_generator.py
│
├── retrieval/
│   └── retriever.py
│
├── vector_store/
│   └── faiss_index_builder.py
│
├── data/
│   ├── knowledge_base.json
│   ├── chunks.json
│   └── quiz_scores.json
│
├── .gitignore
├── requirements.txt
└── README.md
⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-career-coach.git
cd ai-career-coach
2️⃣ Create virtual environment
python -m venv AI_venv

Activate:

Windows

AI_venv\Scripts\activate

Mac/Linux

source AI_venv/bin/activate
3️⃣ Install dependencies
pip install -r requirements.txt
🔑 Environment Variables

Create a .env file in the root directory.

GROQ_API_KEY=your_api_key_here

This keeps API keys secure and prevents them from being pushed to GitHub.

▶️ Run the Application
streamlit run app/app.py

The application will open in your browser.

📊 Example Use Cases

Users can:

Revise Data Structures

Generate OOP flashcards

Practice DBMS interview questions

Take AI-generated quizzes

Track their learning progress

👥 Collaboration

To collaborate:

Fork the repository

Create a feature branch

Submit a pull request

🔮 Future Improvements

AI tutor chat interface

Flashcard flip animation

Leaderboard system

More knowledge sources

Improved analytics

📜 License

This project is open-source and available under the MIT License.

🙌 Acknowledgements

This project uses open-source tools from:

Streamlit

FAISS

Sentence Transformers

Groq
