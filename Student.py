class Student:

    def __init__(self, student_id, name, course, year_level, gpa, is_active=True):
        self.student_id = student_id
        self.name = name.title()
        self.course = course.title()
        self.year_level = year_level.title()
        self.gpa = gpa
        self.is_active = is_active

    def deactivate(self):
        if self.is_active:
            self.is_active = False
            return True
        return False

    def activate(self):
        if not self.is_active:
            self.is_active = True
            return True
        return False

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "course": self.course,
            "year_level": self.year_level,
            "gpa": self.gpa,
            "is_active": self.is_active,
        }

    @classmethod
    def from_dict(cls, item):
        return cls(
            item["student_id"],
            item["name"],
            item["course"],
            item["year_level"],
            item["gpa"],
            item["is_active"],
        )

    def __str__(self):
        status = "Enrolled." if self.is_active == True else "Not enrolled."
        return (
            f"ID: {self.student_id} | Name: {self.name} | Course: {self.course} | Year: {self.year_level}\n"
            f"GPA: {self.gpa:.1f} | Status: {status}"
        )
