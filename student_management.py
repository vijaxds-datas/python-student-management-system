students = []      #Empty list

def add_student():                         #function
    name = input("Enter student name: ")
    age = input("Enter age: ")
    department = input("Enter department: ")

    student = {                           #dictionary
        "Name": name,
        "Age": age,
        "Department": department
    }

    students.append(student)              #appending the "student" named dictionary to the empty list "students"
    print("Student added successfully!\n")


def view_students():                          
    if not students:
        print("No student records found.\n")
    else:
        for i, student in enumerate(students, start=1):
            print(f"\nStudent {i}")
            for key, value in student.items():
                print(f"{key}: {value}")


def search_student():
    search_name = input("Enter student name to search: ")

    found = False

    for student in students:
        if student["Name"].lower() == search_name.lower():
            print("\nStudent Found:")
            for key, value in student.items():
                print(f"{key}: {value}")
            found = True

    if not found:
        print("Student not found.\n")


def delete_student():
    delete_name = input("Enter student name to delete: ")

    for student in students:
        if student["Name"].lower() == delete_name.lower():
            students.remove(student)
            print("Student deleted successfully!\n")
            return

    print("Student not found.\n")


while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
