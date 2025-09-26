# main.py

import argparse
from student_manager import StudentManager

def main():
    parser = argparse.ArgumentParser(description="🎓 EduTrack CLI – Student Performance Manager")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add Student
    add_parser = subparsers.add_parser("add", help="Add a new student")
    add_parser.add_argument("name", type=str, help="Student's full name")
    add_parser.add_argument("age", type=int, help="Age")
    add_parser.add_argument("student_class", type=str, help="Class (e.g. 8A, 10B)")
    add_parser.add_argument("--gender", choices=["M", "F", "O"], default="O", help="Gender")

    # Add Grade
    grade_parser = subparsers.add_parser("grade", help="Add grade for a student")
    grade_parser.add_argument("student_id", type=str, help="Student ID")
    grade_parser.add_argument("subject", type=str, help="Subject name")
    grade_parser.add_argument("marks", type=int, help="Marks (0-100)")

    # List Students
    subparsers.add_parser("list", help="List all students")

    # View Performance
    perf_parser = subparsers.add_parser("performance", help="View a student's performance")
    perf_parser.add_argument("student_id", type=str, help="Student ID")

    # Delete Student
    del_parser = subparsers.add_parser("delete", help="Delete a student")
    del_parser.add_argument("student_id", type=str, help="Student ID")

    args = parser.parse_args()
    manager = StudentManager()

    # CLI Routing
    if args.command == "add":
        manager.add_student(args.name, args.age, args.student_class, args.gender)
    elif args.command == "grade":
        manager.add_grade(args.student_id, args.subject, args.marks)
    elif args.command == "list":
        manager.list_students()
    elif args.command == "performance":
        manager.view_performance(args.student_id)
    elif args.command == "delete":
        manager.delete_student(args.student_id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
