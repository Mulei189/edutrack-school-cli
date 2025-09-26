# storage.py

import json
import os
from student import Student

STUDENT_FILE = "students.json"

def load_students():
    if not os.path.exists(STUDENT_FILE):
        return []

    try:
        with open(STUDENT_FILE, "r") as f:
            data = json.load(f)
            return [Student.from_dict(item) for item in data]
    except json.JSONDecodeError:
        print("⚠️ Error: Failed to parse students.json. Starting fresh.")
        return []

def save_students(students):
    with open(STUDENT_FILE, "w") as f:
        data = [student.to_dict() for student in students]
        json.dump(data, f, indent=4)
