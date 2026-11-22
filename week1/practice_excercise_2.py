# Practice Exercise 2 for Week 1

# Gather user input related to the bug report
project_name = input("Enter project name: ")
bug_id = input("Enter bug ID: ")
bug_description = input("Enter bug description: ")
bug_severity = int(input("Enter bug severity(1-5): "))
estimated_fix_time_in_hours = float(
    input("Enter estimated fix time in hours: "))
developers_hourly_rate = float(input("Enter developer's hourly rate: "))
bug_reproducible = input("Is the bug reproducible? (yes/no): ")


# Validate bug severity input
bug_severity = int(bug_severity)
if bug_severity < 1 or bug_severity > 5:
    print("Invalid bug severity. It should be a value between 1 and 5.")
    exit()

# Validate bug reproducible input
if bug_reproducible.lower() not in ["yes", "no"]:
    print("Invalid input for bug reproducible. It should be 'yes' or 'no'.")
    exit()

# Calculate the estimated fixing cost
estimated_fixing_cost = estimated_fix_time_in_hours * developers_hourly_rate

# Calculating testing cost for the bug fix
testing_cost = estimated_fixing_cost * 0.25

# Calculating total cost for the bug fix
total_cost = estimated_fixing_cost + testing_cost

# Display the calculated costs
print("\n\n\n*****Bug Report Summary*****")
print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Bug Description: {bug_description}")
print(f"Bug Severity: {bug_severity}")
print(f"Bug Reproducible: {bug_reproducible}")
print(f"Estimated fix time (hours): {estimated_fix_time_in_hours}")
print(f"Estimated fixing cost: ${estimated_fixing_cost:.2f}")
print(f"Testing cost: ${testing_cost:.2f}")
print(f"Total cost: ${total_cost:.2f}")

print("*****Additional Developer Notes*****")
if bug_severity >= 4:
    print("Critical Severity bug.")
if bug_reproducible.lower() == "yes" and bug_severity >= 4:
    print("Critical and reproducible bug needs immediate attention.")
if estimated_fix_time_in_hours > 8:
    print("May require more than 1 business day to resolve.")
if total_cost > 1000:
    print("Total cost for the bug fix exceeds $1000.")
