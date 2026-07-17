from database.db import init_db
from services.course_service import add_course, get_all_courses

def test_add_course():
    init_db()

    add_course("Math", "Basic Mathematics")
    courses = get_all_courses()

    assert len(courses) > 0
    last = courses[-1]

    assert last.name == "Math"
    assert last.description == "Basic Mathematics"
