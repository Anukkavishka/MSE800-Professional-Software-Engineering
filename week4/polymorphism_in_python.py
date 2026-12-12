"""This class will contain code explaining polymorphism principle in oop"""

from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name    
    def get_name(self):
        return self.name
    @abstractmethod
    def sound(self):
        pass    
    

class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"
    
#this will result in error since Animal is an abstract class
#animal = Animal()

# Example usage
# Using polymorphism to make animals sound without checking their types explicitly
def make_animal_sound(animal):
    print(f"{animal.get_name()} says {animal.sound()}")

dog = Dog("Buddy")
cat = Cat("Whiskers")

make_animal_sound(dog)
make_animal_sound(cat)


## Do the same example with  if isinstance checks but this is not polymorphisms because we are controlling the flow manually, 
# it's not extensible, when polymorphic behavior is needed for new animal types, we have to modify this code manually

for animal in [dog, cat]:
    if isinstance(animal, Dog):
        print(f"{animal.get_name()} is a Dog and says {animal.sound()}")
    elif isinstance(animal, Cat):
        print(f"{animal.get_name()} is a Cat and says {animal.sound()}")
    else:
        print(f"{animal.get_name()} is an unknown animal and says {animal.sound()}")   

## Following is an example of ducty typing in Python, where we rely on the presence of methods rather than the actual type of the object

class Bird:
    def __init__(self, name):
        self.name = name
    def get_name(self):
        return self.name
    def sound(self):
        return "Chirp!"

bird = Bird("Tweety")
make_animal_sound(bird)