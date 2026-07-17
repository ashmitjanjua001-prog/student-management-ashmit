from .person import Person

class Teacher(Person):
    def __init__(self, name, email, subject):
        super().__init__(name, email)
        self.subject = subject

    def get_role(self):  # polymorphism
        return "Teacher"

    def __str__(self):
        return f"{self.get_role()}: {self.name} ({self.email}) [Subject: {self.subject}]"
