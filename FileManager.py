import json
from Student import Student


class FileManager:

    def save(self, student_manager):
        data = []

        for student in student_manager.students:
            data.append(student.to_dict())

        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)

    def load(self, student_manager):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            return

        student_manager.students.clear()

        highest_id = 0

        for item in data:
            student = Student.from_dict(item)

            student_manager.students.append(student)

            if student.student_id > highest_id:
                highest_id = student.student_id

        student_manager.student_id = highest_id + 1
