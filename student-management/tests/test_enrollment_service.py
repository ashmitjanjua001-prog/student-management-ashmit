from database.db import init_db
from services.student_service import add_student, get_all_students
from services.course_service import add_course, get_all_courses
from services.enrollment_service import enroll_student, get_all_enrollments

def test_enrollment():
    init_db()

    add_student("Test User", "test@example.com", "R002")
    student_id = get_all_students()[-1].roll_no

    add_course("Science", "Basic Science")
    course_id = get_all_courses()[-1].id

    enroll_student(student_id, course_id)
    enrollments = get_all_enrollments()

    assert len(enrollments) > 0
