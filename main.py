students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name=input("Enter the name of student:- ")
        roll = input("Enter roll number: ")
        marks = input("Enter marks: ")

        student = {
            "name": name,
            "roll": roll,
            "marks": marks
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students)==0:
            print("No student found.")
        else:
            print("\nStudent List:")
            for s in students:
                 print(f"Name: {s['name']} | Roll: {s['roll']} | Marks: {s['marks']}")


    elif choice == "3":
        search = input("Enter name to search: ")
        found = False

        for s in students:
            if s['name'].lower() == search.lower():
                print(f"Found → Name: {s['name']} | Roll: {s['roll']}")
                found = True

        if not found:
            print("Student not found.")


    elif choice == "4":
        delete_name = input("Enter name to delete: ")
        found = False

        for s in students:
            if s['name'].lower() == delete_name.lower():
                students.remove(s)
                print("Student deleted successfully!")
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "5":
        print("Exiting...")
        break


    else :
        print("Invalid choice")