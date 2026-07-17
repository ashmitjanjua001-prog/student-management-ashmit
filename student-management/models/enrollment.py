class Enrollment:
    def __init__(self, id, student_id, course_id):
        self.id = id
        self.student_id = student_id
        self.course_id = course_id

    def __str__(self):
        return f"Enrollment #{self.id}: Student {self.student_id} -> Course {self.course_id}"
