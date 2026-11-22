# Print statements example
""" print("Hello, World!");
print("one", "two", "three");
print("one", "two", sep="-");
print("one", "two", end="!\n"); """

""" age = int(input("Enter your age: "));
height = float(input("Enter your height: "));
print(age, height);

 """
# you can also use """ for multi-line comments/string values in Python
message = """This is a multi-line message
that spans across several lines
using triple quotes."""

# print(message);

# Calculate the total cost based on item quantities and multipliers using multiple lines for readability
""" item1 = 20
item2 = 30
item3 = 40
total = (item1 * 2 
         + item2 * 3 
         + item3 * 4);
print("Total:", total)"""

# also we could use the backslash (\) for line continuation instead of parentheses
"""total = item1 * 2 \
        + item2 * 3 \
        + item3 * 4
print("Total with backslash:", total)
print("Monday",
      "is the first day of the week",
      "We all hate mondays")
 """
# escape characters example
""" print("Hello\tWorld");
print("Hello\nWorld");
print("Hello\\World"); 
print("I'm \"Batman\""); #same goes for single quotes, you can escape them with a backslash as well """

# exercise 1: Calculate average test scores

""" test_score1 = float(input("Enter test score 1: "))
test_score2 = float(input("Enter test score 2: "))
test_score3 = float(input("Enter test score 3: "))

average = (test_score1 + test_score2 + test_score3)/3
print("Average Score:", average)
 """




""" # Conditional statement example
if True:
    print("This is true");
else:
    print("This is false"); """


# string formatting using f string

# name = "Alice";
# print(f"Hello, {name}!");

# pi = 3.14159
# print(f"The value of pi to two decimal places is approximately {pi:.2f}");

# rate = 0.1234
# print(f"Your score is {rate:.2%}");  # output ->  12.34

    
# exercise 2: sum and product of two numbers

# get input from the user
# num1 = float(input("Enter number 1: "))
# num2 = float(input("Enter number 2: "))

# # calculate sum and product
# sum_result = num1 + num2
# product_result = num1 * num2

# # display the results
# print(f"Sum of inputs: {sum_result}")
# print(f"Product of inputs: {product_result}")   



# exercise 3: BMI Calculator

# get user input for height and weight
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))

# calculate BMI
bmi = weight / (height ** 2)

# display the result
print(f"Your BMI is: {bmi:.2f}")