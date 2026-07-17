from database.db import init_db
from services.student_service import add_student, get_all_students

def test_add_student():
    init_db()

    add_student("Test User", "test@example.com", "R001")
    students = get_all_students()

    assert len(students) > 0
    last = students[-1]

    assert last.name == "Test User"
    assert last.email == "test@example.com"
    assert last.roll_no == "R001"
