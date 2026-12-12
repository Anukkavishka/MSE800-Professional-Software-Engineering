"""Ths class will contain code explaining abstraction principle in oop"""

from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name    
    def get_name(self):
        return self.name
    @abstractmethod
    def make_sound(self):
        pass    
    

class Dog(Animal):
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"
    
#this will result in error since Animal is an abstract class
#animal = Animal()

# Example usage
dog = Dog("Buddy")
cat = Cat("Whiskers")

print(f"{dog.get_name()} says {dog.make_sound()}")
print(f"{cat.get_name()} says {cat.make_sound()}")



