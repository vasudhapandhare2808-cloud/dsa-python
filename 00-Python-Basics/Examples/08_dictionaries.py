"""
Topic: Dictionaries in Python
Author: Vasudha Pandhare
Description:
This program demonstrates how dictionaries store data in key-value pairs.
"""

student = {
    "Name": "Vasudha",
    "College": "MIT WPU",
    "CGPA": 8.13,
    "Semester": 7
}

print("Student Details")

for key, value in student.items():
    print(f"{key}: {value}")