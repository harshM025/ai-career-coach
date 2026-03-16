import sys
import os
import re
import json
import time
import pandas as pd
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from generator.revision_generator import generate_revision
from generator.flashcard_generator import generate_flashcards
from generator.interview_generator import generate_interview_questions
from generator.quiz_generator import generate_quiz


st.set_page_config(
    page_title="AI Career Coach",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Career Coach")
st.caption("AI-Powered Computer Science Learning Platform")


# ---------------------------------------------------
# SAVE SCORE
# ---------------------------------------------------

def save_score(topic, score, total):

    data = {
        "topic": topic,
        "score": score,
        "total": total
    }

    try:
        with open("data/quiz_scores.json", "r") as f:
            scores = json.load(f)
    except:
        scores = []

    scores.append(data)

    with open("data/quiz_scores.json", "w") as f:
        json.dump(scores, f, indent=4)


# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Revision Assistant",
        "Flashcards",
        "Interview Prep",
        "Quiz",
        "Quiz Dashboard"
    ]
)


# ---------------------------------------------------
# REVISION
# ---------------------------------------------------

if page == "Revision Assistant":

    topic = st.text_input("Enter topic")

    if st.button("Generate Revision"):

        result = generate_revision(topic)
        st.markdown(result)


# ---------------------------------------------------
# FLASHCARDS
# ---------------------------------------------------

elif page == "Flashcards":

    st.header("🧠 Flashcards")

    topic = st.text_input("Enter topic")

    if st.button("Generate Flashcards"):

        with st.spinner("Generating flashcards..."):

            result = generate_flashcards(topic)

        st.session_state.flashcards = result

    if "flashcards" in st.session_state:

        raw_cards = st.session_state.flashcards.split("Q:")

        cards = [c.strip() for c in raw_cards if "A:" in c]

        for i, card in enumerate(cards):

            question, answer = card.split("A:")

            with st.expander(f"Flashcard {i+1}"):

                st.markdown(
                    f"""
                    **Question**

                    {question}
                    """
                )

                if st.button(f"Show Answer {i}"):

                    st.success(answer)


# ---------------------------------------------------
# INTERVIEW QUESTIONS
# ---------------------------------------------------

elif page == "Interview Prep":

    topic = st.text_input("Enter topic")

    if st.button("Generate Questions"):

        result = generate_interview_questions(topic)
        st.markdown(result)


# ---------------------------------------------------
# QUIZ
# ---------------------------------------------------

elif page == "Quiz":

    st.header("AI Quiz")

    topic = st.text_input("Enter topic")

    if st.button("Generate Quiz"):

        quiz_text = generate_quiz(topic)

        st.session_state.quiz_text = quiz_text
        st.session_state.score = 0
        st.session_state.current_q = 0
        st.session_state.topic = topic
        st.session_state.submitted = False

    if "quiz_text" in st.session_state:

        raw_questions = st.session_state.quiz_text.split("Question:")

        questions = [
            q.strip() for q in raw_questions
            if "Correct Answer:" in q
        ]

        total_questions = len(questions)
        current = st.session_state.current_q

        st.progress(current / total_questions)

        if current < total_questions:

            q = questions[current]

            parts = q.split("Correct Answer:")

            question_text = parts[0].strip()

            question_text = question_text.replace("A)", "\nA)")
            question_text = question_text.replace("B)", "\nB)")
            question_text = question_text.replace("C)", "\nC)")
            question_text = question_text.replace("D)", "\nD)")

            correct = parts[1].strip()[0].upper()

            explanation = ""

            if "Explanation:" in parts[1]:
                explanation = parts[1].split("Explanation:")[1].strip()

            st.markdown(f"### Question {current+1}")
            st.markdown(question_text)

            answer = st.radio(
                "Choose your answer",
                ["A", "B", "C", "D"],
                key=f"q{current}"
            )

            if not st.session_state.submitted:

                if st.button("Submit Answer"):

                    st.session_state.submitted = True

                    if answer == correct:

                        st.success("Correct Answer")
                        st.session_state.score += 1

                    else:

                        st.error(f"Wrong Answer. Correct Answer: {correct}")

                        if explanation:
                            st.info(f"Explanation: {explanation}")

            else:

                if st.button("Next Question"):

                    st.session_state.current_q += 1
                    st.session_state.submitted = False
                    st.rerun()

        else:

            score = st.session_state.score

            percentage = (score / total_questions) * 100

            st.success(f"Final Score: {score}/{total_questions}")

            col1, col2 = st.columns(2)

            col1.metric("Score", f"{score}/{total_questions}")
            col2.metric("Accuracy", f"{percentage:.1f}%")

            save_score(st.session_state.topic, score, total_questions)

            if st.button("Start New Quiz"):

                del st.session_state.quiz_text
                del st.session_state.current_q
                del st.session_state.score
                del st.session_state.topic
                del st.session_state.submitted

                st.rerun()

        st.expander("Debug Quiz Output").write(st.session_state.quiz_text)

# ---------------------------------------------------
# DASHBOARD
# ---------------------------------------------------

elif page == "Quiz Dashboard":

    st.header("📊 Learning Analytics Dashboard")

    try:

        with open("data/quiz_scores.json") as f:
            scores = json.load(f)

        df = pd.DataFrame(scores)

        # --- Metrics ---
        total_quizzes = len(df)
        avg_score = round((df["score"].sum() / df["total"].sum()) * 100, 1)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Quizzes Taken", total_quizzes)
        col2.metric("Average Accuracy", f"{avg_score}%")
        col3.metric("Topics Practiced", df["topic"].nunique())

        st.divider()

        # --- Score History Table ---
        st.subheader("📄 Score History")

        df["accuracy"] = (df["score"] / df["total"]) * 100

        styled_df = df.style.format({
            "accuracy": "{:.1f}%"
        })

        st.dataframe(styled_df, use_container_width=True)

        st.divider()

        # --- Charts ---
        col1, col2 = st.columns(2)

        with col1:

            st.subheader("📊 Score by Topic")

            topic_scores = df.groupby("topic")["score"].mean()

            st.bar_chart(topic_scores)

        with col2:

            st.subheader("📈 Accuracy Trend")

            accuracy_trend = (df["score"] / df["total"]) * 100

            st.line_chart(accuracy_trend)

        st.divider()

        # --- Topic Performance ---
        st.subheader("🎯 Topic Performance Breakdown")

        topic_accuracy = (df.groupby("topic")["score"].sum() /
                          df.groupby("topic")["total"].sum()) * 100

        topic_df = topic_accuracy.reset_index()
        topic_df.columns = ["Topic", "Accuracy"]

        st.dataframe(topic_df, use_container_width=True)

    except:

        st.info("No quiz attempts yet.")