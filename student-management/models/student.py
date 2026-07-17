from .person import Person

class Student(Person):
    def __init__(self, name, email, roll_no):
        super().__init__(name, email)  # inheritance
        self.roll_no = roll_no

    def get_role(self):  # polymorphism
        return "Student"

    def __str__(self):
        return f"{self.get_role()}: {self.name} ({self.email}) [Roll: {self.roll_no}]"
