import math


class Student:
    def __init__(self, name):
        input_name = name.strip()
        if not input_name:
            raise ValueError("Invalid student name input cannot be empty")
        self.name = input_name
        self._grade_course = {}

    def add_grade(self, course, grade):
        course_key = course.lower().strip()
        if not course_key:
            raise InvalidCourse("unable to add grade without course is empty")
        if (
            not isinstance(grade, (int, float))
            or isinstance(grade, bool)
            or math.isnan(grade)
        ):
            raise InvalidGrade("grade have to be a number", grade)
        if grade < 0 or grade > 100:
            raise InvalidGrade("grades must be between 0 to 100 inclusive", grade)
        self._grade_course.setdefault(course_key, []).append(grade)

    def course_average(self, course):
        course_key = course.lower().strip()
        if course_key not in self._grade_course:
            raise InvalidCourse(course=course_key)
        total_grade = 0
        for num in self._grade_course[course_key]:
            total_grade += num
        return total_grade / len(self._grade_course[course_key])

    def list_course(self):
        return list(self._grade_course)

    def overall_average(self):
        """Pools every grade and current enrolled courses then calculate and return the average."""
        if not self._grade_course:
            raise NoGrades(
                "overall average cannot be called on a student without grades"
            )
        grade_count = 0
        total_grade = 0
        for course in self._grade_course:
            for grade in self._grade_course[course]:
                total_grade += grade
                grade_count += 1
        return total_grade / grade_count

    def __str__(self):
        return f"Student Name: {self.name} \n Grades: {self._grade_course}"


class Course:
    def __init__(self, name):
        name_input = name.lower().strip()
        if not name_input:
            raise ValueError("course name is empty")
        self.name = name_input
        self._roster = []

    def enroll(self, student):
        if not isinstance(student, Student):
            raise InvalidEnrollment(student, "enrollment need a student")
        if self.name not in student.list_course():
            raise InvalidEnrollment(
                student, "needs at least one grade in the course to be enrolled"
            )
        for person in self._roster:
            if student == person:
                raise InvalidEnrollment(
                    student,
                    f"student '{student.name}' is already enrolled",
                )
        self._roster.append(student)

    def report(self):
        if not self._roster:
            raise NoStudentsEnrolled(
                f"There currently no students enrolled in {self.name}"
            )

        return f"{self.name} Report:\n" + "\n".join(
            [
                f"  -{student.name}: {student.course_average(self.name):.2f}"
                for student in self._roster
            ]
        )

    def current_students(self):
        return list(self._roster)

    def class_average(self):
        """Calculate the course average by summing all students' course average for the current course and dividing by number of students"""
        if not self._roster:
            raise NoStudentsEnrolled(f"There are no current students in {self.name}")

        total_sum = 0
        for student in self._roster:
            total_sum += student.course_average(self.name)
        return total_sum / len(self._roster)

    def top_student(self):
        if not self._roster:
            raise NoStudentsEnrolled(f"There are no current students in {self.name}")

        student_average = []

        for student in self._roster:
            student_average.append((student, student.course_average(self.name)))

        highest_grade = max(grade[1] for grade in student_average)

        top = []
        for student, average in student_average:
            if math.isclose(average, highest_grade):
                top.append(student)

        return top

    def remove_student(self, student):
        if student not in self._roster:
            raise StudentDoesNotExistInCourse(
                "Student that does not exist in the course cannot be removed"
            )
        self._roster.remove(student)

    def __str__(self):
        return f"{self.name}: {len(self._roster)} students"


class GradeBook:
    def __init__(self):
        self._students = {}
        self._courses = {}

    def list_students(self):
        return list(self._students)

    def list_courses(self):
        return list(self._courses)

    def add(self, student):
        student_name = student.strip()
        if not student_name:
            raise ValueError("Cannot add student without a name to a gradebook")
        if student_name in self._students:
            raise DuplicateStudent(
                f"student with the name {student_name} already exist in the gradebook"
            )

        self._students[student_name] = Student(student_name)

    def find(self, student):
        student_name = student.strip()
        if student_name not in self._students:
            raise StudentNotFound

        return self._students[student_name]


# Custom Exception


class InvalidGrade(ValueError):
    def __init__(self, msg, grade=None):
        self._grade = grade
        self.msg = msg
        super().__init__(self.msg)

    def __str__(self):
        return f"{self._grade} {self.msg}"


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
        return f"{self.course}: {self.msg}"


class NoGrades(Exception):
    pass


class NoStudentsEnrolled(Exception):
    pass


class StudentDoesNotExistInCourse(Exception):
    pass


class DuplicateStudent(Exception):
    pass


class StudentNotFound(Exception):
    pass


# Helper Functions
def letter_grade(grade):
    if grade > 100 or grade < 0:
        raise InvalidGrade("grade cannot below 0 or above 100")
    elif grade < 60:
        return "F"
    elif grade < 70:
        return "D"
    elif grade < 80:
        return "C"
    elif grade < 90:
        return "B"
    elif grade <= 100:
        return "A"


# Localised Main
def main():
    tony = Student("Tony Stark")
    ella = Student("Ella Snow")
    tony.add_grade("math", 100)
    ella.add_grade("  MAth", 70)
    ella.add_grade("  Math", 75)

    math = Course(" Math")
    math.enroll(tony)
    math.enroll(ella)
    print(math.class_average())
    print(math.top_student())
    print(math.report())


if __name__ == "__main__":
    main()
