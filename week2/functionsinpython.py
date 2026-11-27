# Functions in python
"""
This script demonstrates the use of functions in Python.
Definition how we declare body with indentation and how to call a function and return values from functions
we can pass expressions as arguments to functions. square(2+3*5) it will work after the expression is evaluated.
"""


def square(number):
    return number * number


def cube(number):
    return number * number * number


print(square(3))
print(cube(3))

# inbuilt functions in Python
print(abs(-5))
print(len("Hello"))
print(max(1, 5, 3))
print(min(1, 5, 3))

# passing expressions as arguments to functions
print(square(2+3*5))

# we can define expectig data type hints


def square_with_hint(number: int) -> int:
    return number * number


print(square_with_hint(4))

# we can also define type hints for multiple parameters


def add_numbers(a: int, b: int) -> int:
    return a + b


print(add_numbers(3, 5))

# Local variable


def local_variable_example():
    local_var = 10
    return local_var


print(local_variable_example())
# Trying to access local variable outside its scope will result in an error
# print(local_var)  # Uncommenting this line will raise a NameError


# Global variable
global_var = 20


def global_variable_example():
    return global_var


print(global_variable_example())

# Modifying global variable inside a function


def modify_global_variable():
    global global_var
    global_var += 5
    return global_var


print(modify_global_variable())

# For this course there is a standard of using max limit of 40 lines per function

# exercise: function to print the highest mark from a collection of marks


def print_highest_mark(collection_of_marks):
    return max(collection_of_marks)


print(print_highest_mark([85, 92, 78, 90]))
