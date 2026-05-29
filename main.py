
print("=== student management system===")

student = {}

def calculate_grade(average):
    if average >= 75:
        return "A"
    elif average >=65:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "f"

def add_student():
    student_id = input("Enter your ID: ")

    if student_id in student:
        print("student id already exists")

        return
    name = input("Enter your name: ")
    maths = int(input("Enter your marks: "))
    science = int(input("Enter your marks: "))
    english = int(input("Enter your marks: "))

    total = maths+science+english
    average = total/3
    grade = calculate_grade("average")

    student[student_id] = {
        name : "name",
        maths:"maths",
        science:"science",
        english:"english",
        total:"total",
        average:"average",
        grade:"grade",
    }

