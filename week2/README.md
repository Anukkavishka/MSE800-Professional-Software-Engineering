# Week 2: Functions and Classes in Python

## Overview
Week 2 covers fundamental object-oriented programming concepts in Python, focusing on functions and classes. These are essential building blocks for writing modular, reusable, and maintainable code.

## Contents

### 1. `functionsinpython.py`
Comprehensive guide to working with functions in Python.

**Topics Covered:**
- **Function Definition & Declaration**: Demonstrates how to define functions with proper indentation
- **Return Values**: Shows how functions return values
- **Expressions as Arguments**: Examples of passing expressions (e.g., `square(2+3*5)`) to functions
- **Built-in Functions**: 
  - `abs()` - Absolute value
  - `len()` - Length of strings/collections
  - `max()` - Maximum value
  - `min()` - Minimum value
- **Type Hints**: Function parameter and return type annotations (e.g., `def square_with_hint(number: int) -> int:`)
- **Variable Scope**:
  - Local variables and scope limitations
  - Global variables and the `global` keyword
  - Modifying global variables within functions
- **Code Standards**: Maximum 40 lines per function (course requirement)
- **Exercise**: Function to find the highest mark from a collection

**Key Functions:**
- `square(number)` - Returns the square of a number
- `cube(number)` - Returns the cube of a number
- `add_numbers(a, b)` - Adds two numbers with type hints
- `print_highest_mark(collection_of_marks)` - Returns the highest mark from a list

---

### 2. `classesinpython.py`
Introduction to object-oriented programming with classes in Python.

**Topics Covered:**
- **Class Definition**: Creating a `Student` class with constructor and methods
- **Object Creation**: Instantiating objects from class definitions
- **Attributes**: Storing data within class instances (name, mark)
- **Methods**: Implementing class methods like `greet()` and `has_passed()`
- **String Methods**: Comprehensive examples of built-in string manipulation:
  - Case conversion: `upper()`, `lower()`, `capitalize()`
  - String searching: `find()`, `startswith()`, `endswith()`
  - String splitting: `split()`
  - Counting: `count()`
  - Type checking: `isalpha()`, `isdigit()`, `isspace()`, `isalnum()`, etc.
  - Text alignment: `center()`, `ljust()`, `rjust()`
  - Whitespace handling: `strip()`
- **Exercise**: Create a `GreetingStringManipulator` class that:
  - Accepts user input with first and last names (alphabetic characters only, separated by space)
  - Implements two methods for greeting:
    - `greet_with_find()` - Uses string find method
    - `greeting_with_string_slicing()` - Uses string slicing

**Key Classes:**
- `Student` - Basic class demonstrating attributes and methods
- `GreetingStringManipulator` - Practical example using string methods and slicing

---

## Learning Objectives

By completing Week 2, you should understand:
1. How to define and call functions with proper syntax
2. How to use type hints for better code documentation
3. The concept of variable scope (local vs. global)
4. How to create and instantiate classes
5. How to work with class attributes and methods
6. Common string manipulation techniques
7. How to design classes that solve practical problems

## Running the Code

To run the functions example:
```bash
python functionsinpython.py
```

To run the classes example (requires user input):
```bash
python classesinpython.py
```

## Code Standards
- Maximum 40 lines per function
- Use type hints for function parameters and return types
- Input validation where applicable (e.g., ensuring space-separated names)
