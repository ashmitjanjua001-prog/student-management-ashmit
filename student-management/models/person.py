class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def get_role(self):
        return "Person"

    def __str__(self):
        return f"{self.get_role()}: {self.name} ({self.email})"
