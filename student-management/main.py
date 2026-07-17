from database.db import init_db
from services.student_service import add_student, get_all_students
from services.course_service import add_course, get_all_courses
from services.enrollment_service import enroll_student, get_all_enrollments
from services.report_service import print_reports

from utils.helpers import get_input, get_int
from utils.json_handler import save_json, load_json
from utils.serializer import serialize_student
from utils.validator import validate_email, validate_name, validate_roll_no

def print_menu():
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Add Course")
    print("4. View Courses")
    print("5. Enroll Student")
    print("6. View Enrollments")
    print("7. Export Students to JSON")
    print("8. View Students from JSON")
    print("9. Reports")
    print("0. Exit")

def main():
    init_db()

    while True:
        print_menu()
        choice = get_input("Choose: ")

        if choice == "1":
            name = get_input("Name: ")
            if not validate_name(name):
                print("Invalid name")
                continue

            email = get_input("Email: ")
            if not validate_email(email):
                print("Invalid email")
                continue

            roll = get_input("Roll No: ")
            if not validate_roll_no(roll):
                print("Invalid roll number")
                continue

            add_student(name, email, roll)
            print("Student added.")

        elif choice == "2":
            for s in get_all_students():
                print(s)

        elif choice == "3":
            name = get_input("Course name: ")
            desc = get_input("Description: ")
            add_course(name, desc)
            print("Course added.")

        elif choice == "4":
            for c in get_all_courses():
                print(c)

        elif choice == "5":
            sid = get_int("Student ID: ")
            cid = get_int("Course ID: ")
            enroll_student(sid, cid)
            print("Enrollment created.")

        elif choice == "6":
            for e in get_all_enrollments():
                print(e)

        elif choice == "7":
            students = get_all_students()
            data = [serialize_student(s) for s in students]
            save_json(data, "students.json")
            print("Exported to students.json")

        elif choice == "8":
            print(load_json("students.json"))

        elif choice == "9":
            print_reports()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
