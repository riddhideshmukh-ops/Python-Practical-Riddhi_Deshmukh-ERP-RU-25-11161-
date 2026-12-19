

# Unit 5 - Q5.2
# Student Performance Analysis

import pandas as pd
import matplotlib.pyplot as plt

# Creating student data
data = {
    "Name": ["Aman", "Riya", "Rahul", "Neha", "Karan",
             "Priya", "Ravi", "Simran", "Arjun", "Anu",
             "Tina", "Jay", "Maya", "Dev", "Sara",
             "Om", "Ira", "Raj", "Nina", "Vik"],

    "Python": [85, 72, 91, 45, 88, 67, 79, 55, 96, 62,
               81, 74, 90, 58, 86, 69, 77, 93, 64, 82],

    "Maths": [78, 68, 95, 50, 84, 73, 80, 60, 92, 65,
              88, 71, 89, 55, 91, 70, 76, 94, 63, 83],

    "DBMS": [90, 75, 89, 42, 86, 70, 82, 58, 98, 67,
             84, 73, 92, 61, 88, 72, 79, 95, 66, 85],

    "Java": [82, 70, 93, 48, 90, 65, 77, 57, 94, 64,
             86, 76, 91, 59, 87, 68, 80, 92, 62, 84],

    "Statistics": [88, 74, 90, 40, 85, 69, 81, 56, 97, 63,
                   83, 72, 94, 60, 89, 71, 78, 96, 65, 86]
}

df = pd.DataFrame(data)

subjects = ["Python", "Maths", "DBMS", "Java", "Statistics"]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Calculate grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("\nStudent Report:")
print(df)

# Subject averages
average = df[subjects].mean()

print("\nSubject Averages:")
print(average)

# 1. Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(subjects, average, label="Average Marks")
plt.bar_label(bars)

plt.title("Subject Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")

plt.savefig("bar_chart.png")
plt.show()

# 2. Pie Chart
grade_count = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1 if x == grade_count.idxmax() else 0
             for x in grade_count.index]
)

plt.title("Grade Distribution")
plt.legend()
plt.savefig("pie_chart.png")
plt.show()

# 3. Histogram
plt.figure(figsize=(8, 5))

plt.hist(df["Percentage"], bins=6, edgecolor="black")

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")

plt.savefig("histogram.png")
plt.show()

print("\nAll Charts Saved Successfully!")
