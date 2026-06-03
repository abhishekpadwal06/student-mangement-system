import sqlite3

from add_students import add_student
from update_students import update_student
from delete_students import delete_student
from search_students import search_student
from view_all_students import view_student

conn = sqlite3.connect("students.db")
c = conn.cursor()
print("Database Connected Successfully!")

c.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY, 
        name TEXT,
        branch TEXT, 
        div TEXT, 
        roll INT,
        cgpa FLOAT
    )
""")
conn.commit()

print("\n---------- Student Management System ----------\n")
print("1. Add a new student")
print("2. Update an existing student data")
print("3. Delete an existing student's data")
print("4. Search an existing student's data")
print("5. View all students")
print("6. Exit")

while True: 
    choice = int(input("\nWhat would you like to do? (Enter a number between 1-6): "))
    if choice == 1:
        with open("stud_id_count.txt", "r+") as f:
            id = f.read()
        
        name = input("Enter name: ")
        branch = input("Enter branch: ")
        div = input("Enter div: ")
        roll = int(input("Enter roll: "))
        cgpa = float(input("Enter cgpa: "))
        print(add_student(id, name, branch, div, roll, cgpa, c, conn))

    elif choice == 2: 
        name = input("Enter name of student you want to update: ")
        field = input("Which field do you want to update? (name/branch/div/roll/cgpa): ")
        if(field == "roll" or field == "cgpa"):
            new_value = int(input("Enter updated value: "))
        else:
            new_value = input("Enter updated value: ")

        print(update_student(name, field, new_value, c, conn))
        
    elif choice == 3:
        name = input("Enter the name of the student that you want to delete: ")
        print(delete_student(name, c, conn))

    elif choice == 4:
        name = input("Enter name of student to be searched: ")
        search_student(name, c, conn)

    elif choice == 5:
        view_student(c, conn)

    elif choice == 6:
        print("Exiting...")
        break
