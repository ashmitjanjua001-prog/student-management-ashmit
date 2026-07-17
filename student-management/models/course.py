class Course:
    def __init__(self, id, name, description):
        self.id = id
        self.name = name
        self.description = description

    def __str__(self):
        return f"Course #{self.id}: {self.name} - {self.description}"
