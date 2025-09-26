# student_manager.py

from student import Student
import storage

class StudentManager:
    def __init__(self):
        self.students = storage.load_students()

    def add_student(self, name, age, student_class, gender):
        student = Student(name, age, student_class, gender)
        self.students.append(student)
        storage.save_students(self.students)
        print(f"✅ Added student: {student}")

    def list_students(self):
        if not self.students:
            print("📭 No students found.")
            return

        print("📋 Student List:")
        for student in self.students:
            print(student)

    def add_grade(self, student_id, subject, marks):
        student = self._find_student(student_id)
        if student:
            try:
                student.add_grade(subject, marks)
                storage.save_students(self.students)
                print(f"✅ Added grade for {student.name}: {subject} = {marks}")
            except ValueError as e:
                print(f"❌ {e}")
        else:
            print(f"❌ Student with ID '{student_id}' not found.")

    def view_performance(self, student_id):
        student = self._find_student(student_id)
        if student:
            print(f"🎯 Performance for {student.name} (ID: {student.student_id}):")
            if not student.grades:
                print("No grades available.")
                return
            for subject, mark in student.grades.items():
                print(f" - {subject}: {mark}")
            print(f"📊 Average: {student.average()} | GPA: {student.get_gpa()}")
        else:
            print(f"❌ Student with ID '{student_id}' not found.")

    def delete_student(self, student_id):
        student = self._find_student(student_id)
        if student:
            self.students.remove(student)
            storage.save_students(self.students)
            print(f"🗑️ Deleted student: {student}")
        else:
            print(f"❌ Student with ID '{student_id}' not found.")

    def _find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
