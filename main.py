print("=== Student Management System ===")

student = {}

def calculate_grade(average):
    if average >= 75:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "F"

def add_student():
    student_id = input("Enter your ID: ")

    if student_id in student:
        print("Student ID already exists")
        return

    name = input("Enter your name: ")
    maths = int(input("Enter Maths marks: "))
    science = int(input("Enter Science marks: "))
    english = int(input("Enter English marks: "))

    total = maths + science + english
    average = total / 3
    grade = calculate_grade(average)

    student[student_id] = {
        "name": name,
        "maths": maths,
        "science": science,
        "english": english,
        "total": total,
        "average": average,
        "grade": grade
    }

    print("Student added successfully!")

def view_students():
    if not student:
        print("No student found.")
        return

    for student_id, details in student.items():
        print("\nStudent ID:", student_id)
        print("Name:", details["name"])
        print("Maths:", details["maths"])
        print("Science:", details["science"])
        print("English:", details["english"])
        print("Total:", details["total"])
        print("Average:", details["average"])
        print("Grade:", details["grade"])

def search_student():
    student_id = input("Enter Student ID to search: ")

    if student_id in student:
        details = student[student_id]

        print("\nStudent ID:", student_id)
        print("Name:", details["name"])
        print("Maths:", details["maths"])
        print("Science:", details["science"])
        print("English:", details["english"])
        print("Total:", details["total"])
        print("Average:", details["average"])
        print("Grade:", details["grade"])
    else:
        print("Student not found.")

def update_student():
    student_id = input("Enter Student ID to update: ")

    if student_id not in student:
        print("Student not found.")
        return

    name = input("Enter new name: ")
    maths = int(input("Enter new Maths marks: "))
    science = int(input("Enter new Science marks: "))
    english = int(input("Enter new English marks: "))

    total = maths + science + english
    average = total / 3
    grade = calculate_grade(average)

    student[student_id] = {
        "name": name,
        "maths": maths,
        "science": science,
        "english": english,
        "total": total,
        "average": average,
        "grade": grade
    }

    print("Student updated successfully!")

def delete_student():
    student_id = input("Enter Student ID to delete: ")

    if student_id in student:
        del student[student_id]
        print("Student deleted successfully!")
    else:
        print("Student not found.")



while True:
    print("\n===== Main Menu =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")



    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Program stopped.")
        break
    else:
        print("Invalid choice. Please try again.")