from gradebook.storage import load_data, save_data
from gradebook.models import Student, Course, Enrollment


def add_student(name):
    data = load_data()

    if data["students"]:
        new_id = max(s["id"] for s in data["students"]) + 1
    else:
        new_id = 1

    student = Student(new_id, name)
    data["students"].append(student.to_dict())
    save_data(data)

    return student


def add_course(code, title):
    data = load_data()

    for course in data["courses"]:
        if course["code"].lower() == code.lower():
            raise ValueError("Course code already exists.")

    new_course = Course(code, title)
    data["courses"].append(new_course.to_dict())
    save_data(data)

    return new_course


def enroll(student_id, course_code):
    data = load_data()

    student_exists = False
    for student in data["students"]:
        if student["id"] == student_id:
            student_exists = True
            break

    if not student_exists:
        raise ValueError("Student not found.")

    course_exists = False
    for course in data["courses"]:
        if course["code"].lower() == course_code.lower():
            course_exists = True
            break

    if not course_exists:
        raise ValueError("Course not found.")

    for enrollment in data["enrollments"]:
        if enrollment["student_id"] == student_id and enrollment["course_code"].lower() == course_code.lower():
            raise ValueError("Student is already enrolled in this course.")

    new_enrollment = Enrollment(student_id, course_code)
    data["enrollments"].append(new_enrollment.to_dict())
    save_data(data)

    return new_enrollment


def add_grade(student_id, course_code, grade):
    data = load_data()

    enrollment_found = None
    for enrollment in data["enrollments"]:
        if (
            enrollment["student_id"] == student_id and
            enrollment["course_code"].lower() == course_code.lower()
        ):
            enrollment_found = enrollment
            break

    if not enrollment_found:
        raise ValueError("Enrollment not found.")

    if not isinstance(grade, (int, float)):
        raise ValueError("Grade must be numeric.")
    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100.")

    enrollment_found["grades"].append(grade)

    save_data(data)

    return enrollment_found


def list_students():
    data = load_data()
    return sorted(data["students"], key=lambda s: s["id"])


def list_courses():
    data = load_data()
    return sorted(data["courses"], key=lambda c: c["code"].lower())


def list_enrollments():
    data = load_data()
    return sorted(data["enrollments"], key=lambda e: (e["student_id"], e["course_code"].lower()))


def compute_average(student_id, course_code):
    data = load_data()

    for enrollment in data["enrollments"]:
        if (
            enrollment["student_id"] == student_id and
            enrollment["course_code"].lower() == course_code.lower()
        ):
            grades = enrollment.get("grades", [])
            if not grades:
                raise ValueError("No grades available for this enrollment.")
            return sum(grades) / len(grades)

    raise ValueError("Enrollment not found.")


def compute_gpa(student_id):
    data = load_data()
    averages = []

    for enrollment in data["enrollments"]:
        if enrollment["student_id"] == student_id:
            grades = enrollment.get("grades", [])
            if grades:
                averages.append(sum(grades) / len(grades))

    if not averages:
        raise ValueError("No grade enrollments found for this student.")

    return sum(averages) / len(averages)
