import pandas as pd
import numpy as np
import statistics

# =====================================
# Read CSV File
# =====================================

df = pd.read_csv("answers.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# =====================================
# Total Participants
# =====================================

total_participants = len(df)

print("\n" + "=" * 70)
print("TOTAL PARTICIPANTS IN THE QUIZ")
print("=" * 70)

print(total_participants)

# =====================================
# Quiz Matrix Results
# =====================================

quiz_matrix = df.copy()

# Convert answers to A/B/C/D only
for question in ["Q1", "Q2", "Q3", "Q4"]:
    quiz_matrix[question] = quiz_matrix[question].str[0]

quiz_matrix = quiz_matrix[
    [
        "Name",
        "Q1",
        "Q2",
        "Q3",
        "Q4",
        "Total Score"
    ]
]

print("\n" + "=" * 70)
print("QUIZ MATRIX RESULTS")
print("=" * 70)

print()
print(quiz_matrix)

# =====================================
# Total Marks Obtained By All Participants
# =====================================

total_marks = df["Total Score"].sum()

print("\n" + "=" * 70)
print("TOTAL MARKS OBTAINED BY ALL PARTICIPANTS")
print("=" * 70)

print(total_marks)

# =====================================
# Total Marks Obtained Per Question
# =====================================

correct_answers = {
    "Q1": "A. Kelantan",
    "Q2": "B. Roti Canai",
    "Q3": "A. Kajang",
    "Q4": "C. Pulau Penang"
}

question_results = []

for question, correct_answer in correct_answers.items():

    correct_count = (df[question] == correct_answer).sum()

    question_results.append({
        "Question": question,
        "Correct Participants": correct_count
    })

question_df = pd.DataFrame(question_results)

print("\n" + "=" * 70)
print("TOTAL MARKS OBTAINED PER QUESTION")
print("=" * 70)

print()
print(question_df.to_string(index=False))

#Score Statistic

scores = df["Total Score"]

mean_score = np.mean(scores)

median_score = np.median(scores)

mode_score = statistics.mode(scores)

highest_score = np.max(scores)

lowest_score = np.min(scores)

print("\n" + "=" * 70)
print("SCORE STATISTICS")
print("=" * 70)

print(f"\nMean Value for Score: {mean_score:.2f}")

print(f"Median Value for Score: {median_score}")

print(f"Mode Value for Score: {mode_score}")

print(f"\nLowest Score: {lowest_score}")

print(f"Highest Score: {highest_score}")

print("\n" + "=" * 70)
print("END OF QUIZ MATRIX REPORT")
print("=" * 70)