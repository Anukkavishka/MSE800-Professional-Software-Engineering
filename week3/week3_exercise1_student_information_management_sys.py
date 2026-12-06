import mysql.connector


def connect_to_database():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",# committing this value because this is just for a locally hosted db
        database="python_test_db"
    )


def execute_command(query):
    connection = connect_to_database()
    cursor = connection.cursor()
    cursor.execute(query)
    connection.commit()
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


class YoobeeStudentInformationMS:
    def __init__(self):
        self.create_students_table()

    def create_students_table(self):
        execute_command(
            "CREATE TABLE IF NOT EXISTS students ("
            "id INTEGER PRIMARY KEY, "
            "name TEXT NOT NULL, "
            "age INTEGER NOT NULL, "
            "address TEXT)"
        )

    def add_student(self, id, name, age, address):
        execute_command(
            f"INSERT INTO students (id, name, age, address) VALUES ({id},'{name}', {age}, '{address}')"
        )

    def get_all_students(self):
        return execute_select_query("SELECT * FROM students")

    def get_student_by_id(self, id):
        return execute_select_query(f"SELECT * FROM students WHERE id = {id}")

    def delete_student(self, id):
        execute_command(
            f"DELETE FROM students WHERE id = {id}"
        )

    def get_student_by_name(self, name):
        return execute_select_query(f"SELECT * FROM students WHERE name = '{name}'")

    def get_student_by_student_id(self, id):
        return execute_select_query(f"SELECT * FROM students WHERE id = {id}")

    def update_student_address(self, id, address):
        execute_command(
            f"UPDATE students SET address = '{address}' WHERE id = {id}"
        )

    def update_student_age(self, id, age):
        execute_command(
            f"UPDATE students SET age = {age} WHERE id = {id}"
        )

# Continuos Execution for the Simple Book Management System
studentMS = YoobeeStudentInformationMS()
while True:
    print("\nSimple Student Information Management System")
    print("""Please use the following instructions when using the systems:
        \nAdd Student => ADD student_id,name,age,address
        \nRemove Student by ID => REMOVE student_id
        \nSearch Student by ID => SEARCH student_id
        \nUpdate Student Address => UPDATE_ADDRESS student_id,new_address
        \nUpdate Student Age => UPDATE_AGE student_id,new_age
        \nExit => EXIT""")
    
    choice = input("\nEnter your command: ")

    if choice.lower().startswith('add'):
        id, name, age, address = choice[4:].split(',', maxsplit=3)
        studentMS.add_student(int(id), name, int(age), address)
        for student in studentMS.get_all_students():
            print(student)
    elif choice.lower().startswith('remove'):
        id = int(choice[7:].strip())
        studentMS.delete_student(id)
        for student in studentMS.get_all_students():
            print(student)
    elif choice.lower().startswith('search'):
        id = int(choice[7:].strip())
        results = studentMS.get_student_by_student_id(id)
        if results:
            for student in results:
                print(student)
        else:
            print("Student not found.\n existing students are:")
            for student in studentMS.get_all_students():
                print(student)
    elif choice.lower().startswith('update_address'):
        id, new_address = choice[15:].split(',', maxsplit=1)
        studentMS.update_student_address(int(id), new_address)
        for student in studentMS.get_all_students():
            print(student)
    elif choice.lower().startswith('update_age'):
        id, new_age = choice[11:].split(',', maxsplit=1)
        studentMS.update_student_age(int(id), int(new_age))
        for student in studentMS.get_all_students():
            print(student)
    elif choice.lower().startswith('exit'):
        break
    else:
        print("Invalid choice. Please try again.")