from StudentManager import StudentManager
from FileManager import FileManager

student_manager = StudentManager()
file_manager = FileManager()
file_manager.load(student_manager)


def menu():
    print("===== STUDENT MANAGER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student by ID")
    print("4. Search Student by Name")
    print("5. Update GPA")
    print("6. Activate Student")
    print("7. Deactivate Student")
    print("8. Delete Student")
    print("9. Save & Exit\n")


# Add student: name, course, year_level, gpa
def add_student():
    name = input("Name: ")
    course = input("Course: ")
    year_level = input("Year level: ")
    gpa = float(input("GPA: "))

    student_manager.add_student(name, course, year_level, gpa)
    save()


# Display all students
def display_students():
    print("===== STUDENTS =====")
    student_manager.display_students()


# Search student by ID, reusable for searching ID
def search_student_id():
    while True:
        try:
            student_id = int(input("ID: "))

        except ValueError:
            print("IDs are whole numbers ONLY.")
            continue

        if student_id < 1:
            print("ID's starts from 1.")
            continue

        student = student_manager.search_student_id(student_id)

        if student is None:
            print("Student not found.\n")
            break

        else:
            print(f"===== {student.name}'s Info =====")
            print(f"{student}\n")


# Search student by name
def search_student_name():
    while True:

        name = input("Name: ")

        student = student_manager.search_student_name(name)

        if student is None:
            print("Student not found.\n")
            break

        else:
            print(f"===== {student.name}'s Info =====")
            print(f"{student}\n")
            break


# Update GPA by searching ID
def update_gpa():

    while True:
        display_students()

        try:
            student_id = int(input("ID: "))

        except ValueError:
            print("IDs are whole numbers ONLY.")
            continue

        student = student_manager.search_student_id(student_id)
        print(f"===== {student.name}'s Info =====")
        print(f"{student}\n")

        gpa = float(input("Update GPA: "))

        student_manager.update_gpa(student_id, gpa)

        save()
        break


def activate_student():
    display_students()

    student_id = int(input("ID: "))

    student_manager.activate_student(student_id)

    save()


def deactivate_student():
    display_students()

    student_id = int(input("ID: "))

    student_manager.deactivate_student(student_id)

    save()


def delete_student():
    display_students()

    student_id = int(input("ID: "))

    student_manager.delete_student(student_id)

    save()


def save():
    file_manager.save(student_manager)


def main():

    while True:

        menu()
        try:
            choice = int(input("Choice: "))

        except ValueError:
            print("Invalid choice.")
            continue

        if choice < 1 or choice > 9:
            print("Choose from 1-9 ONLY.")
            continue

        match choice:
            case 1:
                add_student()

            case 2:
                display_students()

            case 3:
                search_student_id()

            case 4:
                search_student_name()

            case 5:
                update_gpa()

            case 6:
                activate_student()

            case 7:
                deactivate_student()

            case 8:
                delete_student()

            case 9:
                save()
                break


if __name__ == "__main__":
    main()
