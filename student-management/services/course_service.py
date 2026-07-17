from database.db import get_connection
from models.course import Course

def add_course(name, description):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO courses (name, description) VALUES (?, ?)",
        (name, description)
    )
    conn.commit()
    conn.close()

def get_all_courses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, description FROM courses")
    rows = cur.fetchall()
    conn.close()
    return [Course(r[0], r[1], r[2]) for r in rows]
