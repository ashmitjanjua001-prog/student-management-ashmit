def serialize_student(student):
    return {
        "name": student.name,
        "email": student.email,
        "roll_no": student.roll_no,
        "role": student.get_role()
    }
