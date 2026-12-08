import math


class Student:
    def __init__(self, name):
        input_name = name.strip()
        if not input_name:
            raise ValueError("Invalid student name input cannot be empty")
        self.name = input_name
        self.grade_course = {}

    def add_grade(self, course, grade):
        course_input = course.strip()
        if not course_input or not grade:
            raise InvalidGrade(
                "unable to add grade without both course and grade inputed"
            )
        if (
            not isinstance(grade, (int, float))
            or isinstance(grade, bool)
            or math.isnan(grade)
        ):
            raise InvalidGrade("grade have to be a number", grade)
        if grade < 0 or grade > 100:
            raise InvalidGrade("grades must be between 0 to 100 inclusive", grade)
        course_key = course.lower().strip()
        self.grade_course.setdefault(course_key, []).append(grade)

    def course_average(self, course):
        course_key = course.lower().strip()
        if course_key not in self.grade_course or not course_key:
            raise InvalidCourse(course_key)
        total_grade = 0
        for num in self.grade_course[course_key]:
            total_grade += num
        return total_grade / len(self.grade_course[course_key])

    def list_course(self):
        if not self.grade_course:
            raise InvalidCourse(f"{self.name} is currently not enrolled in any courses")
        print(f"{self.name} current courses:")
        for course in self.grade_course:
            print(f" - {course}")

    def overall_average(self):
        """Calculate and returns the student's average of every grade and current enrolled courses."""
        if not self.grade_course:
            raise InvalidGrade(
                "overall average cannot be called on a student without grades"
            )
        grade_count = 0
        total_grade = 0
        for course in self.grade_course:
            for grade in self.grade_course[course]:
                total_grade += grade
                grade_count += 1
        return total_grade / grade_count

    def __str__(self):
        return f"Student Name: {self.name} \n Grades: {self.grade_course}"


class Course:
    def __init__(self, name):
        if not name:
            raise ValueError("course name is empty")
        self.name = name.lower().strip()
        self.students = []

    def enroll(self, student):
        if not student or not isinstance(student, Student):
            raise InvalidEnrollment(student, "enrollment need a student")

        for person in self.students:
            if student.name == person.name:
                raise InvalidEnrollment(student)
        self.students.append(student)

    def report(self):
        print(f"{self.name} report:")
        for student in self.students:
            print(f"{student.course_average(self.name)}")

    def __str__(self):
        return f"{self.name}: {len(self.students)} students"


# Custom Exceptions


class InvalidGrade(ValueError):
    def __init__(self, msg, grade=None):
        self.grade = grade
        self.msg = msg
        super().__init__(self.msg)

    def __str__(self):
        return f"{self.grade} {self.msg}"


class InvalidEnrollment(Exception):
    def __init__(self, student, msg="student enrollement is invalid"):
        self.student = student
        self.msg = msg
        super().__init__(self.msg)

    def __str__(self):
        return f"{self.student} {self.msg}"


class InvalidCourse(Exception):
    def __init__(self, msg="student is not enrolled in course", course=None):
        self.course = course
        self.msg = msg
        super().__init__(self.msg)

    def __str__(self):
        return f"{self.course}: {self.course}"


# Helper Functions
def letter_grade(average):
    if average < 60:
        return "F"
    elif average < 70:
        return "D"
    elif average < 80:
        return "C"
    elif average < 90:
        return "B"
    elif average <= 100:
        return "A"


# Localised Main
def main():
    student = Student("Tony Stark")
    student.add_grade("Math", 85)
    student.add_grade("math", 90)
    student.add_grade("English", 75)
    student.add_grade("History", 100)

    math = Course("Math")
    math.enroll(student)
    print(student)
    print(student.course_average("Math"))
    print(student.overall_average())
    print(math)
    math.report()
    student.list_course()


if __name__ == "__main__":
    main()
