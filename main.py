import argparse
from gradebook.service import (
    add_student, add_course, enroll, add_grade,
    list_students, list_courses, list_enrollments,
    compute_average, compute_gpa
)


def main():
    parser = argparse.ArgumentParser(description="Gradebook CLI")
    subparsers = parser.add_subparsers(dest="command")

    parser_student = subparsers.add_parser("add-student")
    parser_student.add_argument("--name", required=True)

    parser_course = subparsers.add_parser("add-course")
    parser_course.add_argument("--code", required=True)
    parser_course.add_argument("--title", required=True)

    parser_enroll = subparsers.add_parser("enroll")
    parser_enroll.add_argument(
        "--student-id", dest="student_id", type=int, required=True
    )
    parser_enroll.add_argument(
        "--course-code", dest="course_code", required=True
    )

    parser_grade = subparsers.add_parser("add-grade")
    parser_grade.add_argument(
        "--student-id", dest="student_id", type=int, required=True
    )
    parser_grade.add_argument(
        "--course-code", dest="course_code", required=True
    )
    parser_grade.add_argument("--grade", type=float, required=True)

    parser_list = subparsers.add_parser("list")
    parser_list.add_argument("--students", action="store_true")
    parser_list.add_argument("--courses", action="store_true")
    parser_list.add_argument("--enrollments", action="store_true")

    parser_avg = subparsers.add_parser("avg")
    parser_avg.add_argument(
        "--student-id", dest="student_id", type=int, required=True
    )
    parser_avg.add_argument(
        "--course-code", dest="course_code", required=True
    )

    parser_gpa = subparsers.add_parser("gpa")
    parser_gpa.add_argument(
        "--student-id", dest="student_id", type=int, required=True
    )

    args = parser.parse_args()

    try:
        if args.command == "add-student":
            student = add_student(args.name)
            print("Student added successfully.")
            print(f"ID: {student.id} | Name: {student.name}")

        elif args.command == "add-course":
            course = add_course(args.code, args.title)
            print("Course added successfully.")
            print(f"Code: {course.code} | Title: {course.title}")

        elif args.command == "enroll":
            enrollment = enroll(args.student_id, args.course_code)
            print("Enrollment created successfully.")
            print(
                f"Student ID: {enrollment.student_id} | "
                f"Course Code: {enrollment.course_code}"
            )

        elif args.command == "add-grade":
            result = add_grade(args.student_id, args.course_code, args.grade)
            print("Grade added successfully.")
            print(
                f"Student ID: {result['student_id']} | "
                f"Course Code: {result['course_code']} | "
                f"Grades: {result['grades']}"
            )

        elif args.command == "list":
            if args.students:
                for s in list_students():
                    print(f"ID: {s['id']} | Name: {s['name']}")

            if args.courses:
                for c in list_courses():
                    print(f"Code: {c['code']} | Title: {c['title']}")

            if args.enrollments:
                for e in list_enrollments():
                    print(
                        f"Student ID: {e['student_id']} | "
                        f"Course: {e['course_code']} | "
                        f"Grades: {e['grades']}"
                    )

        elif args.command == "avg":
            avg = compute_average(args.student_id, args.course_code)
            print(f"Average: {avg:.2f}")

        elif args.command == "gpa":
            gpa = compute_gpa(args.student_id)
            print(f"GPA: {gpa:.2f}")

        else:
            parser.print_help()

    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
