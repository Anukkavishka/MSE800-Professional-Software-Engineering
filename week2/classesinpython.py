# Classes in Python
"""
This section demonstrates the use of classes in Python.
We will define a class, create objects, and access attributes and methods.
"""


class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def greet(self):
        return f"Hello, my name is {self.name} and my mark is {self.mark}."

    def has_passed(self):
        return self.mark >= 50


# Creating an object of the Student class
alice = Student("Alice", 85)
print(alice.greet())
print(alice.has_passed())


# These are the popular string class methods that we can use to manipulate strings
""" example_string = "Hello, World!"
print(example_string.upper())  # Convert to uppercase
print(example_string.lower())  # Convert to lowercase
print(example_string.replace("World", "Python"))  # Replace substring
print(example_string.split(","))  # Split string by comma
print(example_string.startswith("Hello"))  # Check if string starts with "Hello"
print(example_string.endswith("World!"))  # Check if string ends with "World!"      
print(example_string.find("World"))  # Find the index of substring "World"
print(example_string.count("o"))  # Count occurrences of the character "o"
print(example_string.isalpha())  # Check if all characters are alphabetic
print(example_string.isdigit())  # Check if all characters are digits
print(example_string.isspace())  # Check if all characters are whitespace
print(example_string.isalnum())  # Check if all characters are alphanumeric
print(example_string.islower())  # Check if all characters are lowercase
print(example_string.isupper())  # Check if all characters are uppercase
print(example_string.istitle())  # Check if the string is titlecased
print(example_string.center(20))  # Center the string within a width of 20 characters
print(example_string.ljust(20))  # Left-justify the string within a width of 20 characters
print(example_string.rjust(20))  # Right-justify the string within a width of 20 characters
print(example_string.strip())  # Remove leading and trailing whitespace
print(example_string.capitalize())  # Capitalize the first character of the string """

# Exercise greeting the user by the name after getting the inputs for first and last names
"""names should be seperated by a single space and they can contain only alphabetic characters"""
user_input = input("Enter your first and last name separated by a space: ")


class GreetingStringManipulator:
    def __init__(self, user_input):
        self.user_input = user_input
        find_space_index = self.user_input.find(" ")
        if find_space_index != -1:
            self.first_name, self.last_name = user_input.split(" ")

    def greet_with_split(self):
        full_name = f"{self.first_name.capitalize()} {self.last_name.capitalize()}"
        return f"Hello, {full_name}!"

    def greeting_with_string_slicing(self):
        first_name_sliced = self.user_input[:self.user_input.find(
            " ")].capitalize()
        last_name_sliced = self.user_input[self.user_input.find(
            " ") + 1:].capitalize()
        full_name = f"{first_name_sliced} {last_name_sliced}"
        return f"Hello, {full_name}!"


manipulator = GreetingStringManipulator(user_input)
print(manipulator.greet_with_split())
print(manipulator.greeting_with_string_slicing())

# look into more templated string formatting, like passing values based on indexes
#https://docs.python.org/3.6/library/string.html#formatspec