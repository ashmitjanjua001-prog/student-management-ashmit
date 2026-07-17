from database.db import get_connection
from models.enrollment import Enrollment

def enroll_student(student_id, course_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)",
        (student_id, course_id)
    )
    conn.commit()
    conn.close()

def get_all_enrollments():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT e.id, e.student_id, e.course_id
        FROM enrollments e
    """)
    rows = cur.fetchall()
    conn.close()
    return [Enrollment(r[0], r[1], r[2]) for r in rows]
