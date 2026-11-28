user_input = input("Enter your first and last name separated by a space: ")

def greeting_with_string_slicing(user_input):
        first_name_sliced = user_input[:user_input.find(
            " ")].capitalize()
        last_name_sliced = user_input[user_input.find(
            " ") + 1:].capitalize()
        full_name = f"{first_name_sliced} {last_name_sliced}"
        return f"Hello, {full_name}!"
    
print(greeting_with_string_slicing(user_input))