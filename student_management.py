def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")

    with open("students.txt", "a") as file:
        file.write(f"{roll},{name},{course}\n")

    print("✅ Student added successfully!\n")


def view_students():
    try:
        with open("students.txt", "r") as file:
            students = file.readlines()
            if not students:
                print("No students found.\n")
                return

            print("\n--- Student List ---")
            for s in students:
                roll, name, course = s.strip().split(",")
                print(f"Roll: {roll}, Name: {name}, Course: {course}")
            print()
    except FileNotFoundError:
        print("No data file found.\n")


def search_student():
    roll_search = input("Enter Roll Number to search: ")
    found = False

    try:
        with open("students.txt", "r") as file:
            for s in file:
                roll, name, course = s.strip().split(",")
                if roll == roll_search:
                    print(f"✅ Found: {roll}, {name}, {course}\n")
                    found = True
                    break
        if not found:
            print("❌ Student not found.\n")
    except FileNotFoundError:
        print("No data file found.\n")


def delete_student():
    roll_delete = input("Enter Roll Number to delete: ")
    found = False

    try:
        with open("students.txt", "r") as file:
            students = file.readlines()

        with open("students.txt", "w") as file:
            for s in students:
                roll, name, course = s.strip().split(",")
                if roll != roll_delete:
                    file.write(s)
                else:
                    found = True

        if found:
            print("🗑 Student deleted successfully!\n")
        else:
            print("❌ Student not found.\n")

    except FileNotFoundError:
        print("No data file found.\n")


while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("👋 Exiting program.")
        break
    else:
        
        print("Invalid choice. Try again.\n")