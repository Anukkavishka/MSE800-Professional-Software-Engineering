"""Demonstration of Object-Oriented Programming usage in Python."""

""" 
#using functions
def calculate_area(length, width, height):
    return length * width * height;

def calculate_perimeter(length, width, height):
    return 4 * (length + width + height);


length = 5
width = 3
height = 2

print(calculate_area(length, width, height));
"""

## now let's create the similar functionality in a OO way

class Box:
    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.length * self.width * self.height

    def calculate_perimeter(self):
        return 4 * (self.length + self.width + self.height)

#using the class
box = Box(5, 3, 2)
print(box.calculate_area())
print(box.calculate_perimeter())

# super class and subclass demonstations on inheritances using person class and student
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age) ## you can also call it using Person.__init__(self, name, age)
        self.student_id = student_id

    def display_info(self):
        super().display_info()
        print(f"Student ID: {self.student_id}")

#using the subclass
student = Student("Alice", 20, "S12345")
student.display_info()

# extending the same example to demonstrate overriding functionality

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display_info(self):
        super().display_info()
        print(f"Subject: {self.subject}")   

#using the subclass
teacher = Teacher("Bob", 40, "Mathematics")
teacher.display_info()  