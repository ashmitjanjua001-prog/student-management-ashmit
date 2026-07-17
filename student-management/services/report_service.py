from services.student_service import get_all_students
from services.course_service import get_all_courses
from services.enrollment_service import get_all_enrollments

def print_reports():
    print("\n=== REPORTS ===")

    print("\n--- Students ---")
    students = get_all_students()
    if not students:
        print("No students found.")
    else:
        for s in students:
            print(s)

    print("\n--- Courses ---")
    courses = get_all_courses()
    if not courses:
        print("No courses found.")
    else:
        for c in courses:
            print(c)

    print("\n--- Enrollments ---")
    enrollments = get_all_enrollments()
    if not enrollments:
        print("No enrollments found.")
    else:
        for e in enrollments:
            print(e)
