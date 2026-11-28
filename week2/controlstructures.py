# Control structures
"""
This section demonstrates the use of control structures in Python.
We will cover if-else statements, for loops, and while loops.
"""
# Example of if-else statement
x = 10
if x > 0:
    print("x is positive")
else:
    print("x is non-positive")

# Example of for loop
for i in range(5):
    print(f"Iteration {i}")

# Example of while loop
count = 0
while count < 5:
    print(f"Count is {count}")
    count += 1

# Example of nested if-else
y = -5
if y > 0:
    print("y is positive")
elif y == 0:
    print("y is zero")
else:
    print("y is negative")          
    
# Example of nested for loop
for i in range(3):
    for j in range(2):
        print(f"i = {i}, j = {j}")
        


# Example of using break and continue in loops