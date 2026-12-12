from Student import Student

student1 = Student("Alice", 20, "S12345")
student1.display_info()

# demonstrating encapsulation by accessing private attributes

# checking the getter method functionality
print(student1.name)

#setting the name value
student1.name = "Bruce"
print(f"After setting the value : ", student1.name)

# checking the null checking setter method functionality
try:
    student1.name = ""
except Exception as e:
    print(f"Exception occurred: {e}")
    
    










