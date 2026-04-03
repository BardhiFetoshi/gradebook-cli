import os
import json
import unittest

from gradebook.service import (
    add_student,
    add_course,
    enroll,
    add_grade,
    compute_average
)
from gradebook.storage import DATA_FILE


class TestService(unittest.TestCase):
    def setUp(self):
        os.makedirs("data", exist_ok=True)
        with open(DATA_FILE, "w") as file:
            json.dump({
                "students": [],
                "courses": [],
                "enrollments": []
            }, file)

    def test_add_student(self):
        student = add_student("John Doe")
        self.assertEqual(student.id, 1)
        self.assertEqual(student.name, "John Doe")

    def test_add_grade(self):
        student = add_student("John Doe")
        add_course("CS101", "Intro to CS")
        enroll(student.id, "CS101")

        result = add_grade(student.id, "CS101", 95)
        self.assertEqual(result["grades"], [95])

    def test_compute_average(self):
        student = add_student("John Doe")
        add_course("CS101", "Intro to CS")
        enroll(student.id, "CS101")
        add_grade(student.id, "CS101", 90)
        add_grade(student.id, "CS101", 100)

        avg = compute_average(student.id, "CS101")
        self.assertEqual(avg, 95)

    def test_add_grade_without_enrollment_raises_error(self):
        student = add_student("John Doe")
        add_course("CS101", "Intro to CS")

        with self.assertRaises(ValueError):
            add_grade(student.id, "CS101", 95)


if __name__ == "__main__":
    unittest.main()
