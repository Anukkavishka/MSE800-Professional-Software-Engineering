""" This module demonstrates the difference between local and global namespaces in Python.   
A global namespace is created when the module is loaded, and it contains all the global variables and functions defined in the module.
A local namespace is created when a function is called, and it contains all the local variables defined within that function.
"""
""" global_var = 10  # this is a global variable

def demonstrate_local_namespace():
    local_var = 5  # this is a local variable
    print(f"Local variable: {local_var}")
    print(f"Accessing global variable from local namespace: {global_var}")

demonstrate_local_namespace()
print(f"Accessing global variable from global namespace: {global_var}") """
# print(local_var)  # this would raise an error because local_var is not in the global namespace

# if we have the same named variable in both local and global namespaces, the local variable will shadow the global variable within the function
""" def demonstrate_shadowing():
    global_var = 20  # this is a local variable with the same name as the global variable
    print(f"Local variable shadowing global variable: {global_var}")

demonstrate_shadowing()
print(f"Global variable after shadowing: {global_var}") """

# however if you have referenced the global variable from inside the function and if you try to define local var using the same name it will result and UnboundLocalError
""" def demonstrate_unbound_local_error():
    print(f"Accessing global variable: {global_var}")
    global_var = 30  # trying to define a local variable with the same name as the global variable
    print(f"Local variable: {global_var}") """

# demonstrate_unbound_local_error()  # uncommenting this line will raise an UnboundLocalError

# and if we use the global keyword inside the function, we can modify the global variable
""" global_var = 10  # this is a global variable

def demonstrate_global_keyword():
    global global_var
    print(f"Accessing global variable: {global_var}")
    global_var = 40  # modifying the global variable
    print(f"Global variable after modification: {global_var}")

demonstrate_global_keyword()
print(f"Global variable in global namespace after modification: {global_var}") """


