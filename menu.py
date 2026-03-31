student_records = []
def add_student(student_records):
    print("Add the following details:")

    student_id = input("Enter ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    courses = input("Enter Courses (comma separated): ")

    student = {
        'id': student_id,
        'name': name,
        'age': age,
        'courses': courses
    }
    student_records.append(student)
    print("Student added successfully")


def search_student(student_records):
    print("Search by ID:")
    student_id = input("Enter student ID: ")

    found = False

    for student in student_records:
        if student['id'] == student_id:
            print("Student found:")
            print(student)
            found = True
            break

    if not found:
        print("Student not found")


def remove_student(student_records):
    print("Remove by ID:")
    student_id = input("Enter student ID: ")

    found = False

    for student in student_records:
        if student['id'] == student_id:
            student_records.pop(student)
            print("Student removed successfully")
            found = True
            break

    if not found:
        print("Student not found")


def view_students(student_records):
    print("View Student selected")
    if len(student_records) == 0:
        print("No students found")
    else:
        print(student_records)


def unique_courses(student_records):
    print("Get Unique Courses selected")

    courses_set = set()

    for student in student_records:
        course_list = student['courses'].split(",")

        for c in course_list:
            courses_set.add(c.strip())

    if len(courses_set) == 0:
        print("No courses found")
    else:
        print(courses_set)


choice = 0

while choice != 6:
    print("\nMenu")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Get Unique Courses")
    print("5. Remove Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student(student_records)

    elif choice == 2:
        view_students(student_records)

    elif choice == 3:
        search_student(student_records)

    elif choice == 4:
        unique_courses(student_records)

    elif choice == 5:
        remove_student(student_records)

    elif choice == 6:
        print("Exiting...")

    else:
        print("Option not implemented yet")