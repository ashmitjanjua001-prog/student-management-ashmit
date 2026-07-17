from database.db import get_connection
from models.student import Student

def add_student(name, email, roll_no):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (name, email, roll_no) VALUES (?, ?, ?)",
        (name, email, roll_no)
    )
    conn.commit()
    conn.close()

def get_all_students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, email, roll_no FROM students")
    rows = cur.fetchall()
    conn.close()
    return [Student(r[1], r[2], r[3]) for r in rows]
