import streamlit as st
import pandas as pd
from PIL import Image
import csv
import os

# Custom style
st.markdown("""
<style>

.stButton > button {
    background-color: #ff4b4b;
    color: white;
    border-radius: 10px;
    width: 110%;
}

</style>
""", unsafe_allow_html=True)

# Title
st.title("Malaysia Food Quiz")

# Ask name
name = st.text_input("Student Name", "")

if name == "":
    st.warning("Please enter your name.")
    st.stop()

#Read From Question Bank
questions = []

with open("question_bank.txt", "r", encoding="utf-8") as file:

    for line in file:

        if line.strip() == "":
            continue

        data = line.strip().split("|")

        questions.append({
            "type": data[0],
            "question": data[1],
            "options": data[2:6],
            "answer": data[6],
            "image": data[7] if len(data) > 7 and data[7] else None
        })

#Session state
if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "answers" not in st.session_state:
    st.session_state.answers = [None] * len(questions)

if "show_result" not in st.session_state:
    st.session_state.show_result = False

if "saved" not in st.session_state:
    st.session_state.saved = False

#Result Page
if st.session_state.show_result:

    score = 0

    result_data = []

    for i, question in enumerate(questions):

        user_answer = st.session_state.answers[i]
        correct_answer = question["answer"]

        if user_answer == correct_answer:
            result = "Correct"
            score += 1
        else:
            result = "Wrong"

        result_data.append({
            "Question": f"Q{i+1}",
            "Your Answer": user_answer,
            "Correct Answer": correct_answer,
            "Result": result
        })

    st.title("Quiz Results")

    st.subheader(f"Student Name: {name}")

    st.success(f"Final Score: {score}/{len(questions)}")

    # Save to CSV only once

    if not st.session_state.saved:
        with open("answers.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                name,
                *st.session_state.answers,
                score
            ])

        st.session_state.saved = True

#Result Page
    st.write("Let's see your results!")

    df = pd.DataFrame(result_data)

    def color_row(row):

        if row["Result"] == "Correct":
            return ["background-color: lightgreen"] * len(row)

        return ["background-color: lightcoral"] * len(row)

    styled_df = df.style.apply( color_row, axis=1 )

    st.table(styled_df)

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Restart Quiz"):
            st.session_state.current_question = 0
            st.session_state.answers = [None] * len(questions)
            st.session_state.show_result = False
            st.session_state.saved = False

            st.rerun()

    with col2:

        if st.button("Quit"):

            st.stop()

    st.stop()

# Current question
q_index = st.session_state.current_question
q = questions[q_index]

# Progress
st.progress((q_index + 1) / len(questions))

# Question number
st.subheader(f"QUESTION {q_index + 1} OF {len(questions)}")

# Question text
st.write(q["question"])

# Show image
if q["image"]:
    image = Image.open(q["image"])
    st.image(image, width=350)

# Radio buttons
selected = st.radio(
    "",
    q["options"],
    index=None,
    key=f"radio_{q_index}"
)

# Save answer
st.session_state.answers[q_index] = selected

st.divider()

# Buttons
col1, col2, col3 = st.columns(3)

# Previous
with col1:
    if q_index > 0:
        if st.button("Prev"):
            st.session_state.current_question -= 1
            st.rerun()

# Submit
with col2:

    if q_index == len(questions) - 1:

        if st.button("Submit"):

            if None in st.session_state.answers:

                st.error(
                    "Please answer all questions before submitting."
                )

            else:

                st.session_state.show_result = True
                st.rerun()

# Next
with col3:
    if q_index < len(questions) - 1:
        if st.button("Next"):
            st.session_state.current_question += 1
            st.rerun()