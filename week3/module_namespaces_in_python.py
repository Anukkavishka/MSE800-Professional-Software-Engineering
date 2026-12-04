"""Module demonstrating the use of namespaces in Python.
One file per module in Python. Each module has its own namespace.
This means that the variables, functions, and classes defined in one module are not directly accessible in another module unless explicitly imported.
"""
""" import math

print(math.pi)  # imported data value from math module
print(math.sqrt(16))  # imported function from math module

# Or we can select the data and functions we need from the module
from math import pi, sqrt

print(pi)  # imported data value from math module
print(sqrt(16))  # imported function from math module
 """
import circle

print(f"Circle area: {circle.circle_area(5):.2f}")  # using function from circle module
print(f"Circle circumference: {circle.circle_circumference(5):.2f}")  # using function from circle module