# student.py

import uuid
from statistics import mean
from typing import Dict, Optional

class Student:
    def __init__(self, name: str, age: int, student_class: str, gender: str = "O", student_id: Optional[str] = None):
        self.student_id = student_id or str(uuid.uuid4())[:8]  # Unique short ID
        self.name = name
        self.age = age
        self.student_class = student_class
        self.gender = gender
        self.grades: Dict[str, int] = {}  # subject: marks

    def add_grade(self, subject: str, marks: int):
        if 0 <= marks <= 100:
            self.grades[subject] = marks
        else:
            raise ValueError("Marks must be between 0 and 100.")

    def average(self):
        if not self.grades:
            return 0
        return round(mean(self.grades.values()), 2)

    def get_gpa(self):
        avg = self.average()
        # Simple GPA mapping
        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "F"

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "student_class": self.student_class,
            "gender": self.gender,
            "grades": self.grades
        }

    @staticmethod
    def from_dict(data: dict):
        student = Student(
            name=data["name"],
            age=data["age"],
            student_class=data["student_class"],
            gender=data.get("gender", "O"),
            student_id=data["student_id"]
        )
        student.grades = data.get("grades", {})
        return student

    def __str__(self):
        return f"[{self.student_id}] {self.name} | Class: {self.student_class} | Age: {self.age} | GPA: {self.get_gpa()}"
