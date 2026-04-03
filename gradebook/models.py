class Student:
    def __init__(self, student_id, name):
        if not str(name).strip():
            raise ValueError("Name cannot be empty.")

        self.id = student_id
        self.name = name.strip()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name
        }


class Course:
    def __init__(self, code, title):
        if not str(code).strip():
            raise ValueError("Course code cannot be empty.")
        if not str(title).strip():
            raise ValueError("Course title cannot be empty.")

        self.code = code.strip()
        self.title = title.strip()

    def to_dict(self):
        return {
            "code": self.code,
            "title": self.title
        }


class Enrollment:
    def __init__(self, student_id, course_code, grades=None):
        if grades is None:
            grades = []

        if not str(course_code).strip():
            raise ValueError("Course code cannot be empty.")

        if not isinstance(grades, list):
            raise ValueError("Grades must be a list.")

        for grade in grades:
            if not isinstance(grade, (int, float)):
                raise ValueError("Grades must be numeric.")
            if grade < 0 or grade > 100:
                raise ValueError("Grades must be between 0 and 100.")

        self.student_id = student_id
        self.course_code = course_code.strip()
        self.grades = grades

    def add_grade(self, grade):
        if not isinstance(grade, (int, float)):
            raise ValueError("Grade must be numeric.")
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")

        self.grades.append(grade)

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "course_code": self.course_code,
            "grades": self.grades
        }
