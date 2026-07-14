from Student import Student


class StudentManager:

    def __init__(self):
        self.students = []
        self.student_id = 1

    def add_student(self, name, course, year_level, gpa):
        student = Student(self.student_id, name, course, year_level, gpa)
        self.students.append(student)
        self.student_id += 1

    def display_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            print(f"{student}\n")

    def search_student_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def search_student_name(self, name):
        for student in self.students:
            if student.name == name.title():
                return student

        return None

    def update_gpa(self, student_id, gpa):
        student = self.search_student_id(student_id)

        if student is None:
            print("Student not found.\n")
            return

        if gpa < 1 or gpa > 5:
            print("GPA - 1.0(highest) | 5.0(lowest)")

        else:
            student.gpa = gpa
            print(f"===== {student.name}'s Info =====")
            print(f"{student}\n")
            print(f"{student.name}'s GPA updated successfully.\n")

    def activate_student(self, student_id):
        student = self.search_student_id(student_id)

        if student is None:
            print("Student not found.\n")
            return

        if student.activate():
            print(f"{student}\n")
            print(f"ID: {student.student_id} | Name : {student.name} - enrolled.\n")

        else:
            print(f"{student}\n")
            print(
                f"ID: {student.student_id} | Name : {student.name} - already enrolled.\n"
            )

    def deactivate_student(self, student_id):
        student = self.search_student_id(student_id)

        if student is None:
            print("Student not found.\n")
            return

        if student.deactivate():
            print(f"{student}\n")
            print(f"ID: {student.student_id} | Name : {student.name} - unenrolled.\n")

        else:
            print(f"{student}\n")
            print(
                f"ID: {student.student_id} | Name : {student.name} - already unenrolled.\n"
            )

    def delete_student(self, student_id):
        student = self.search_student_id(student_id)

        if student is None:
            print("Student not found.\n")

        else:
            self.students.remove(student)
            print(f"{student.name} is deleted successfully.\n")
