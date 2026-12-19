"""This file contains useful tips and tricks for Python programming."""

numbers = [1, 2, 3]
squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)

### Using list comprehension

# Using list comprehension to achieve the same result in a more concise way
squares_comp = [number ** 2 for number in numbers]
print(squares_comp)

#Using list comprehension with filtering
odd_square_numbers = [number ** 2 for number in numbers if number % 2 != 0 ]
print(odd_square_numbers)

### Using dictionary comprehension

# Using dictionary comprehension to create a mapping of numbers to their squares
squares_dict = {number: number ** 2 for number in numbers}
print(squares_dict)

names = ["Mia", "Allice", "Leo"]
lengths_dic = {name : len(name) for name in names}
print(lengths_dic) 

scores = [45, 79, 51]
graded_dic = {score: ("Pass" if score > 50 else "Fail") for score in scores}
print(graded_dic)

# Zip operation
names = ["Mia", "Allice", "Leo"]
scores = [45, 79, 51]
name_score_mapping = dict(zip(names, scores))
print(name_score_mapping)

## Merge dictionaries with two asterisks
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
merged_dict = {**dict1, **dict2} # when merging, values from dict2 overwrite those from dict1 if keys overlap
print(merged_dict)


# filter a merge dictionary to keep only items with values greater than 2
filtered_merged_dict = {k: v for k, v in merged_dict.items() if v > 2} # we can use either k or v for filtering
print(filtered_merged_dict)

# exeercise : merge the dictionaries and filter based on the grade if it's more than 50
scores = {"Mia": 48, "Leo": 71}
updates = {"Mia": 56, "Ana": 45}

merged_scores = {**scores, **updates}
filtered_merged_scores = {k: v for k, v in merged_scores.items() if v > 50}
print(filtered_merged_scores)

# Using set comprehension to create a set of squares
squares_set = {number ** 2 for number in numbers}
#print(squares_set)

## Using underscore as a throwaway variable

# Using 'underscore' in unpacking when we want to ignore certain values
point = (3, 4)
x, _ = point
print(x)    

# Using 'underscore' in loops when the loop variable is not needed
for _ in range(3):
    print("Loop iteration")

# repeat generating a random number between 1 - 5 using underscore as a throwaway variable
from datetime import date
import random
for _ in range(3):
    print(random.randint(1, 5))
    
# using underscore to group digits
large_number = 1_000_000
print(large_number) 
print(f"{large_number:,}")

## Usage of enumerate()
print("Using enumerate to get index and value:", numbers)
for index, number in enumerate(numbers):
    print(f"Index: {index}, Number: {number}")
    
names = ["Mia", "Allice", "Leo"]
print("Using enumerate to get index and value:", names)
for index, name in enumerate(names, start = 1):
    print(f"Index: {index}, Name: {name}")
    
# Pair values by position with zip()
names = ["Mia", "Allice", "Leo"]
scores = [45, 79, 51]

print(list(zip(names, scores)))

for name, score in zip(names, scores):
    print(f"Name: {name}, Score: {score}")
    
# how zip() handles when unequal lengths of lists are provided
names = ["Mia", "Allice", "Leo"]
scores = [45, 79]
print(list(zip(names, scores)))

# strict = True
""" try:
    print(list(zip(names, scores, strict=True)))
except TypeError as e:
    print("Error:", e) """

print("unpack pairs into columns")
# unpack pairs into columns
# unzip the pairs into separate columns using the * operator
names = ["Mia", "Allice", "Leo"]
scores = [45, 79, 51]
pairs = list(zip(names, scores))
names_column, scores_column = zip(*pairs)
print("Names column:", names_column)
print("Scores column:", scores_column)

# Exercise: enumerate with zip() and unequal lengths and enumerate the pairs
names = ["Mia", "Leo", "Ana"]
scores = [72, 85]
for index, (name, score) in enumerate(zip(names, scores), start = 1):
    print(f"Index: {index}, Name: {name}, Score: {score}")
    
# Lambda functions
print("Lambda functions examples:")
# Example: simple lambda function to add two numbers
add = lambda x, y: x + y
print(add(3, 5))

# Example: using lambda with map()
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(squared_numbers)

# Example: using lambda with filter()
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# Example: using lambda with sorted()
numbers = [5, 2, 9, 1, 7]
sorted_numbers = sorted(numbers, key=lambda x: -x) # sort in descending order
print(sorted_numbers)

# map() with lambda
print("map() with lambda")
numbers = [1, 2, 3, 4, 5]
doubled_numbers = list(map(lambda x: x * 2, numbers))
print(doubled_numbers)

print("filter() with lambda")
# filter() with lambda
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# sorted() with lambda
print("sorted() with lambda")
numbers = [5, 2, 9, 1, 7]
sorted_numbers = sorted(numbers, key=lambda x: -x)
print(sorted_numbers)

#reversed = True
print("sorted() with lambda and reversed = True")
numbers = [5, 2, 9, 1, 7]
sorted_numbers = sorted(numbers, key=lambda x: -x, reverse=True)
print(sorted_numbers)

# sort() by a certain key using lambda
print("sort() by a certain key using lambda")
names = ["Mia", "Leo", "Ana"]
names.sort(key=lambda x:x) # sort alphabetically 
print(names)

# difference between yield and return
print("Difference between yield and return")

def generator_example():
    for i in range(5):
        yield i

def return_example():
    result = []
    for i in range(5):
        result.append(i)
    return result

print("Using yield:")
for value in generator_example():
    print(value)

print("Using return:")
print(return_example()) 


# Compare a list and a generator
print("Comparing a list and a generator:")
list_example = return_example()
generator_example_instance = generator_example()

print("List:", list_example)
print("Generator:", list(generator_example_instance))

from sys import getsizeof

values = [n for n in range(10_000)]
stream = (n for n in range(10_000)) # generator expression

print("Size of list:", getsizeof(values))
print("Size of generator:", getsizeof(stream))
print("Sum of list:", sum(values))
print("Sum of generator:", sum(stream))

# generator is more memory efficient when you process large datasets

# However, generators can only be iterated once, unlike lists which can be reused multiple times.

# tracing a generator when it runs
def traced_generator():
    for i in range(5):
        print(f"Yielding {i}")
        yield i

print("Tracing generator execution:")
for value in traced_generator():
    print(f"Received {value}")
    
values = (n * 10 for n in range(3))
print(next(values))
print("Values from generator:", list(values))
print("Values from generator after next():", list(values)) 

# This demonstrates that after calling next() on a generator, the first value is consumed and won't appear in subsequent iterations.

## format function and f-strings
name = "Alice"
age = 30
print("Using format function: My name is {} and I am {} years old.".format(name, age))
print(f"Using f-string: My name is {name} and I am {age} years old.")

price = 12.5
rate = 0.87

print("Using format function: The price is {} and the rate is {}.".format(price, rate))
print(f"Using f-string: The price is ${price:.2f} and the rate is {rate:.0%}.")

# date format using datetime module 
today = date.today()
print("Using format function: Today's date is {}.".format(today))
print(f"Using f-string: Today's date is {today}.")
    
name = "Tea"
price = 4.5
discount = 0.2
print(f"The price of {name} is ${price:.2f} after the {discount:.0%} discount.")