import mysql.connector

def connect_to_database():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="python_test_db"
    )

def execute_command(query):
    connection = connect_to_database()
    cursor = connection.cursor()
    cursor.execute(query)
    connection.commit() # if you don't commit the changes won't be persisted to the database
    try:
        result = cursor.fetchall()
    except mysql.connector.errors.InterfaceError:
        result = None
    connection.close()
    return result

def execute_select_query(query):
    connection = connect_to_database()
    cursor = connection.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    connection.close()
    return result

#execute_command("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, user_id INTEGER, product TEXT NOT NULL)")   
#execute_command("INSERT INTO orders (id, user_id, product) VALUES (1, 1, 'Laptop')")
#execute_command("INSERT INTO orders (id, user_id, product) VALUES (2, 2, 'Phone')")
#execute_command("INSERT INTO orders (id, user_id, product) VALUES (3, 1, 'Tablet')")
#execute_command("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
#execute_command("INSERT INTO users (id, name) VALUES (1, 'Alice')")
#execute_command("INSERT INTO users (id, name) VALUES (2, 'Bob')")
#execute_command("INSERT INTO users (id, name) VALUES (3, 'Charlie')")
#execute_command("ALTER TABLE users ADD COLUMN email TEXT")
execute_command("UPDATE users SET email = 'alice@example.com' WHERE id = 1")
execute_command("UPDATE users SET email = 'bob@example.com' WHERE id = 2")
execute_command("UPDATE users SET email = 'charlie@example.com' WHERE id = 3")
users = execute_select_query("SELECT * FROM users")
for row in users:
    print(row)

orders = execute_select_query("SELECT * FROM orders")
for row in orders:
    print(row)

orders_with_users = execute_select_query(
    "SELECT orders.id, users.name, orders.product "
    "FROM orders "
    "JOIN users ON orders.user_id = users.id"
)
for row in orders_with_users:
    print(row)