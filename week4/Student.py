from Person import Person

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age) ## you can also call it using Person.__init__(self, name, age)
        self.student_id = student_id

    def display_info(self):
        super().display_info()
        print(f"Student ID: {self.student_id}")
