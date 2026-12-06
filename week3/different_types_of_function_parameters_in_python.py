""" This module demonstrates different types of function parameters in Python.
Python supports several types of function parameters:
1. Positional parameters
2. Default parameters
3. Variable-length parameters (*args)
4. Keyword variable-length parameters (**kwargs)
"""
# 2.Example of default parameters 
""" def greet(name, message="Hello"): # alaways the param with default value should come after the positional parameters
    print(f"{message}, {name}!")

greet("Alice")  # uses the default message
greet("Bob", "Hi")  # overrides the default message """

# 3.Example of variable-length parameters (*args) finding max number 
""" def max_number(*args):
    if args:
        maximum = args[0]
        for num in args:
            if num > maximum:
                maximum = num
        print(f"Max: {maximum}")
    else:
        print("No numbers provided")

max_number(1, 2, 3)
max_number(4, 5, 6, 7) """

# keyword arguments as positional arguments
""" def display_info(name, age):
    print(f"Name: {name}, Age: {age}")

display_info(name="Alice", age=30)
display_info(age=25, name="Bob")
 """
# Exercise for default and variable-length parameters
""" def foo(x=42):
    print(f"x: {x}")

def foo2(x, y=10, *z):
    print(f"x: {x}, y: {y}, z: {z}")
    
foo2(1)
foo2(1, 20)
foo2(1, 20, 30, 40) """

# 4.Example of keyword variable-length parameters (**kwargs) it's a dictionary of keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30)
print_info(city="New York", country="USA")
