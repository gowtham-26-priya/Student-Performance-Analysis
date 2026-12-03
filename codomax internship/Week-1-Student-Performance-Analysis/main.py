import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("STUDENT PERFORMANCE ANALYSIS")
print("--------------------------------")

# Load student dataset
data = pd.read_csv("data/students.csv")

# Display student records
print("\nStudent Details:")
print(data)

# Check dataset information
print("\nDataset Information:")
print(data.info())

# Calculate average marks
subjects = ["Maths", "Science", "English"]

data["Average"] = data[subjects].mean(axis=1)

print("\nStudent Average Marks:")
print(data[["Name", "Average"]])
# Grade calculation

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

data["Grade"] = data["Average"].apply(calculate_grade)

print("\nStudent Grades:")
print(data[["Name", "Average", "Grade"]])
# Identify top and low performers

top_student = data.loc[data["Average"].idxmax()]
low_student = data.loc[data["Average"].idxmin()]

print("\nTOP PERFORMER")
print("-------------------")
print("Name:", top_student["Name"])
print("Average:", top_student["Average"])
print("Grade:", top_student["Grade"])

print("\nLOW PERFORMER")
print("-------------------")
print("Name:", low_student["Name"])
print("Average:", low_student["Average"])
print("Grade:", low_student["Grade"])
# Missing Values Analysis

print("\nMISSING VALUES ANALYSIS")
print("-------------------------")

missing_values = data.isnull().sum()

print(missing_values)

if missing_values.sum() == 0:
    print("\nNo missing values found in the dataset.")
else:
    print("\nMissing values are present in the dataset.")
# Data Visualization

import os

os.makedirs("outputs", exist_ok=True)

# Chart 1: Student Average Marks
plt.figure(figsize=(10, 5))
plt.bar(data["Name"], data["Average"])
plt.title("Student Average Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/student_performance.png")
plt.show()

# Chart 2: Subject-wise Average
subject_average = data[subjects].mean()

plt.figure(figsize=(7, 5))
plt.bar(subject_average.index, subject_average.values)
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("outputs/subject_average.png")
plt.show()

# Chart 3: Grade Distribution
grade_counts = data["Grade"].value_counts().sort_index()

plt.figure(figsize=(7, 5))
plt.pie(grade_counts, labels=grade_counts.index,
        autopct="%1.1f%%", startangle=90)
plt.title("Grade Distribution")
plt.tight_layout()
plt.savefig("outputs/grade_distribution.png")
plt.show()

print("\nAll charts generated successfully!")    
# Attendance Analysis

print("\nATTENDANCE ANALYSIS")
print("----------------------")

average_attendance = data["Attendance"].mean()

print("Average Attendance:", round(average_attendance, 2), "%")

low_attendance = data[data["Attendance"] < 75]

print("\nStudents with Low Attendance:")
if low_attendance.empty:
    print("No students with low attendance.")
else:
    print(low_attendance[["Name", "Attendance"]])


# Final Performance Summary

print("\nFINAL PERFORMANCE SUMMARY")
print("----------------------------")

print("Total Students:", len(data))
print("Class Average:", round(data["Average"].mean(), 2))
print("Highest Average:", round(data["Average"].max(), 2))
print("Lowest Average:", round(data["Average"].min(), 2))

print("\nGrade Distribution:")
print(data["Grade"].value_counts().sort_index())

print("\nPROJECT COMPLETED SUCCESSFULLY!")
