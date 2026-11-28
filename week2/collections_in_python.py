"""
#Lists are usually denoted using [] in python
my_list = [1, 2, 3, 4, 5]
print(my_list)
# You can access elements in a list using their index
print(my_list[0])  # Access the first element
print(my_list[2])  # Access the third element

# You can also modify elements in a list using their index
my_list[1] = 10
print(my_list)

# You can add elements to a list using append
my_list.append(6)
print(my_list)

# You can remove elements from a list using remove
my_list.remove(10)
print(my_list)

# You can also remove elements from a list using pop
my_list.pop()  # Removes the last element
print(my_list)

# You can also get the length of a list using len
print(len(my_list))

# negative index can be used to access elements from the end of the list
print(my_list[-1])  # Access the last element

# list slicing fundamentals
print(my_list[1:4])  # Access elements from index 1 to 3
# You can also use slicing with negative indices
print(my_list[-3:-1])  # Access the third-to-last and second-to-last elements   
# You can also use slicing to get all elements from a certain index to the end
print(my_list[2:])  # Access elements from index 2 to the end      
# You can also use slicing to get all elements from the beginning up to a certain index
print(my_list[:3])  # Access elements from the beginning to index 2

# You can also use slicing to get a copy of the entire list
print(my_list[:])  # Access all elements in the list

#slicing from one list and assigning to another list
new_list = my_list[1:4]
print(new_list)

#replacing elements in a list using slicing
my_list[1:4] = [20, 30, 40]
print(my_list)

#insert elements at a specific index using slicing
my_list[1:1] = [15]  # Insert 15 at index 1
print(my_list)

#removing elements at a specific index using slicing
my_list[1:2] = []  # Remove the element at index 1
print(my_list)

strings = ["Hello", "World", "Python"]
print(' '.join(strings));
print(','.join(strings))     # Join with a comma between elements
print('\n'.join(strings))  # Join with a newline between elements
print('-'.join(strings))  # Join with a -  between elements
print(''.join(strings))  # Join with no separator between elements

"""
### List Functins
L = [1, 2, 2, 3]
L2 = [4, 5]
# Using the index function to find the index of an element  
print(L.index(3))  # Find the index of the element 3

# Using the count function to find the number of occurrences of an element
print(L.count(2))  # Count the occurrences of the element 2

# Using the sort function to sort the list
L.sort()
print(L)  

# Using the reverse function to reverse the list
L.reverse()
print(L)

# Using the copy function to create a shallow copy of the list
copied_list = L.copy()
print(copied_list)  

# Using the clear function to remove all elements from the list
L.clear()
print(L)          

# Using the extend function to add multiple elements to the list
L.extend([1, 2, 3])
print(L)

# Using the insert function to add an element at a specific index
L.insert(1, 5)  # Insert 5 at index 1
print(L)

# Using the remove function to remove a specific element from the list
L.remove(2)  # Remove the element 5
print(L)

# Using the pop function to remove the last element from the list
L.pop()  # Remove the last element
print(L)

# Using the append function to add elements to the end of the list
L = [1, 2, 3]
L.append(4)
print(L) 

# Combined lists using + 
combined_list = L + L2
print(combined_list)

### aliasing problem in lists because assigning one list to another variable creates a reference, not a copy
L_alias = L
L_alias.append(6)
print(L)  # L is also modified because L_alias is just an alias of L

# To avoid aliasing, use the copy method
L_copy = L.copy()
L_copy.append(7)
print(L)  # L remains unchanged
print(L_copy)  # L_copy has the new element 7


### Tuples in Python
# Tuples are immutable sequences, typically used to store collections of heterogeneous data
my_tuple = (1, 2, 3)
print(my_tuple)

# Accessing elements in a tuple
print(my_tuple[0])  # Access the first element
print(my_tuple[-1])  # Access the last element

# Slicing a tuple
print(my_tuple[1:3])  # Access elements from index 1 to 2

# Tuples support concatenation and repetition
print(my_tuple + (4, 5))  # Concatenate tuples
print(my_tuple * 2)  # Repeat the tuple

# Tuples have methods like count and index
print(my_tuple.count(2))  # Count occurrences of 2
print(my_tuple.index(3))  # Find the index of 3


### Dictionaries in Python
# Dictionaries are mutable mappings of key-value pairs
my_dict = {'a': 1, 'b': 2, 'c': 3}
print(my_dict)

# Accessing values in a dictionary
print(my_dict['a'])  # Access the value associated with key 'a'

# Adding or updating key-value pairs
my_dict['d'] = 4  # Add a new key-value pair
my_dict['a'] = 10  # Update the value for key 'a'
print(my_dict)

# Removing key-value pairs
del my_dict['b']  # Remove the key 'b' and its value
print(my_dict)

# Using the get method to access values safely
print(my_dict.get('c'))  # Get the value for key 'c'
print(my_dict.get('z', 'Not Found'))  # Get the value for key 'z', return 'Not Found' if key doesn't exist

# Iterating over keys and values
for key, value in my_dict.items():
    print(f"{key}: {value}")

# Iterating over keys only
for key in my_dict.keys():
    print(f"Key: {key}")

# Iterating over values only
for value in my_dict.values():
    print(f"Value: {value}")

# Checking if a key exists in the dictionary
if 'a' in my_dict:
    print("Key 'a' exists in the dictionary")
else:
    print("Key 'a' does not exist in the dictionary")

# Checking if a value exists in the dictionary
if 10 in my_dict.values():
    print("Value 10 exists in the dictionary")
else:
    print("Value 10 does not exist in the dictionary")

# Clearing all key-value pairs from the dictionary
my_dict.clear()
print(my_dict)  # Should print an empty dictionary {}

bird_count = {'kea': 42, 'weka': 14, 'kiwi': 56}
print(bird_count.get('kea'))  # Print the initial bird count dictionary
print(bird_count.get('kereru', 99))  # Return 99 if 'kereru' is not found
print(bird_count.keys())  # Print all the keys in the bird count dictionary
print(bird_count.values())  # Print all the values in the bird count dictionary
print(bird_count.items())  # Print all the key-value pairs in the bird count dictionary

# Iterating over the bird count dictionary
for bird, count in bird_count.items():
    print(f"{bird}: {count}")
