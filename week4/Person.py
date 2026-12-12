
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")
    
    """How to setup getters for the variables to promote encapsulation"""
    @property    
    def name(self):
        return self.__name;
    
    """How to define setters for the variables to promote encapsulation
    it's better to have the property name to declare the setters
    """
    @name.setter
    def name(self, value):
        if value == "":
            raise Exception("Your name cannot be empty")
        else:
            self.__name = value