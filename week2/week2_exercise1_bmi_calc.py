# BMI Calculator Exercise

# User input for weight and height
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))

# Calculate BMI
bmi = weight / (height ** 2)

# Determine BMI category and output the result
if bmi < 18.5:
    print(f"You are underweight. Your BMI score is {bmi}")
elif 18.5 <= bmi < 24.9:
    print(f"You have a normal weight. Your BMI score is {bmi}")
elif 25 <= bmi < 29.9:
    print(f"You are overweight. Your BMI score is {bmi}")
else:
    print(f"You are obese. Your BMI score is {bmi}")