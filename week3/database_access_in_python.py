"""
This module demonstrates how to access a database in Python.
"""

import sqlite3

def connect_to_database():
    return sqlite3.connect("example.db")

def execute_query(query):
    connection = connect_to_database()
    cursor = connection.cursor()
    cursor.execute(query)
    connection.commit() # if you don't commit the changes won't be persisted to the database
    result = cursor.fetchall()
    connection.close()
    return result

#execute_query("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")

# let's alter the users table to add an email column
#execute_query("ALTER TABLE users ADD COLUMN email TEXT")

# Insert a new user into the users table
#execute_query("INSERT INTO users (id, name, email) VALUES (1,'Alice','alice@example.com')")

# how to insert multiple users using executemany  
""" connection = connect_to_database()
cursor = connection.cursor()
cursor.executemany("INSERT INTO users (id, name, email) VALUES (?,?,?)",
                   [(2,'Bob','bob@example.com'),
                    (3,'Charlie','charlie@example.com')]
                )
connection.commit() # if you don't commit the changes won't be persisted to the database
#result = cursor.fetchall() # not needed for INSERT
connection.close() """

print("All users:")
users = execute_query("SELECT * FROM users")
for row in users:
    print(row)
#print(users)

print("Filtered users:")
# Where clause example
users = execute_query("SELECT * FROM users WHERE id = 2")
for row in users:
    print(row)

print("Sorted by name:")
# Sort by name
users = execute_query("SELECT * FROM users ORDER BY name")
for row in users:
    print(row)

# update example 
execute_query("UPDATE users SET email = 'alice_new@example.com' WHERE id = 1")

print("After update:")
users = execute_query("SELECT * FROM users")
for row in users:
    print(row)

""" print("After deletion:")
execute_query("DELETE FROM users WHERE id = 3")
users = execute_query("SELECT * FROM users")
for row in users:
    print(row) """

#Limit example with offset 
print("Limited users with offset:")
users = execute_query("SELECT * FROM users LIMIT 2 OFFSET 1")
for row in users:
    print(row)
    
# create a another table for join operation demonstration
execute_query("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, user_id INTEGER, product TEXT NOT NULL)")    
# Insert some orders for demonstration
""" execute_query("INSERT INTO orders (id, user_id, product) VALUES (1, 1, 'Laptop')")
execute_query("INSERT INTO orders (id, user_id, product) VALUES (2, 2, 'Phone')")
execute_query("INSERT INTO orders (id, user_id, product) VALUES (3, 1, 'Tablet')") """

print("All orders:")
orders = execute_query("SELECT * FROM orders")
for row in orders:
    print(row)

print("Orders with user information (join):")
orders_with_users = execute_query(
    "SELECT orders.id, users.name, orders.product "
    "FROM orders "
    "JOIN users ON orders.user_id = users.id"
)
for row in orders_with_users:
    print(row)

