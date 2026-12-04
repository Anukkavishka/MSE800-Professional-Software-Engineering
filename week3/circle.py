import math

def circle_area(radius):
    return math.pi * radius ** 2

def circle_circumference(radius):
    return 2 * math.pi * radius 

if __name__ == "__main__": # these code will execute only when this file is run directly not when used after being imported
    radius = 5
    print(f"Circle area: {circle_area(radius):.2f}")
    print(f"Circle circumference: {circle_circumference(radius):.2f}")