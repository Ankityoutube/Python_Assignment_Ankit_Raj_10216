# Name: Ankit Raj
# ERP: RU-25-10216
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).parent

data = {
    "Student": [f"Student_{i:02d}" for i in range(1, 26)],
    "Python": [85, 72, 91, 65, 78, 88, 56, 93, 69, 81, 74, 60, 96, 83, 71, 67, 89, 77, 54, 92, 86, 63, 79, 95, 70],
    "Mathematics": [80, 68, 94, 70, 75, 82, 59, 90, 72, 84, 77, 62, 98, 79, 73, 65, 87, 76, 58, 91, 85, 66, 81, 93, 71],
    "Computer": [92, 75, 89, 64, 82, 90, 55, 95, 70, 86, 78, 61, 97, 85, 74, 68, 91, 79, 52, 94, 88, 67, 83, 96, 72],
    "English": [78, 80, 85, 72, 69, 88, 60, 91, 75, 82, 79, 65, 93, 77, 70, 73, 86, 81, 57, 90, 84, 68, 76, 92, 74],
    "Data_Science": [88, 74, 92, 68, 80, 85, 58, 94, 71, 83, 76, 63, 99, 82, 72, 69, 90, 78, 55, 95, 87, 64, 80, 97, 73]
}

df = pd.DataFrame(data)
subjects = ["Python", "Mathematics", "Computer", "English", "Data_Science"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(assign_grade)
averages = df[subjects].mean()

print("--- STUDENT PERFORMANCE REPORT ---")
print(df.to_string(index=False))
print("\nSubject averages:")
print(averages.round(2))
print("\nGrade distribution:")
print(df["Grade"].value_counts().sort_index())

plt.figure(figsize=(10, 6))
bars = plt.bar(subjects, averages.values, color=["#4472C4", "#ED7D31", "#70AD47", "#A5A5A5", "#8064A2"])
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend(bars, subjects, title="Subjects")
for bar, value in zip(bars, averages.values):
    plt.text(bar.get_x() + bar.get_width() / 2, value + 1, f"{value:.1f}", ha="center")
plt.tight_layout()
plt.savefig(folder / "subject_average_bar.png", dpi=300)
plt.close()

grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
nonzero = grade_counts[grade_counts > 0]
explode = [0.1 if grade == nonzero.idxmax() else 0 for grade in nonzero.index]

plt.figure(figsize=(8, 6))
plt.pie(nonzero.values, labels=nonzero.index, autopct="%1.1f%%",
        startangle=90, explode=explode, shadow=True)
plt.title("Grade Distribution")
plt.legend(nonzero.index, title="Grades")
plt.tight_layout()
plt.savefig(folder / "grade_distribution_pie.png", dpi=300)
plt.close()

plt.figure(figsize=(9, 6))
plt.hist(df["Percentage"], bins=8, edgecolor="black", alpha=0.8)
plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend(["Students"])
plt.tight_layout()
plt.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close()

df.to_csv(folder / "student_performance.csv", index=False)
print("\nSaved three chart images and student_performance.csv in Unit_5.")
