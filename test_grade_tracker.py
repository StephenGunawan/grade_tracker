import pytest

from grade_tracker import (
    Course,
    GradeBook,
    InvalidCourse,
    InvalidEnrollment,
    InvalidGrade,
    NoGrades,
    NoStudentsEnrolled,
    Student,
    StudentDoesNotExistInCourse,
    letter_grade,
)


# Student class tests
def test_student_name():
    matthew = Student(" Matthew Border ")
    assert matthew.name == "Matthew Border"
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("History", 77)

    assert (
        str(matt_georgy)
        == "Student Name: Matt Georgy \n Grades: {'math': [75, 71.5], 'english': [90], 'history': [77]}"
    )


def test_student_name_error():
    with pytest.raises(ValueError):
        Student("  ")
    with pytest.raises(ValueError):
        Student("")
    with pytest.raises(AttributeError):
        Student(1234567)


def test_add_grade():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade(" math", 0)
    matt_georgy.add_grade("math ", 100)
    robert_forger = Student("Robert Forger")
    robert_forger.add_grade("math ", 71.5)
    assert matt_georgy._grade_course == {"math": [75, 0, 100]}
    assert robert_forger._grade_course == {"math": [71.5]}


def test_duplicated_grades_accepted():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade(" math", 0)
    matt_georgy.add_grade("math ", 100)
    matt_georgy.add_grade("math ", 75)
    assert matt_georgy._grade_course == {"math": [75, 0, 100, 75]}


@pytest.mark.parametrize(
    "course, grade, expected",
    [
        ("", "", InvalidCourse),
        ("Math", "", InvalidGrade),
        ("", 70, InvalidCourse),
        ("   ", 10, InvalidCourse),
        ("Math", "Math", InvalidGrade),
        (75, 75, AttributeError),
        (None, 75, AttributeError),
        ("math", True, InvalidGrade),
        ("math", float("nan"), InvalidGrade),
        ("math", -1, InvalidGrade),
        ("math", 100.2, InvalidGrade),
        ("math", float("inf"), InvalidGrade),
        ("math", None, InvalidGrade),
        ("math", 150, InvalidGrade),
    ],
)
def test_bad_grades(course, grade, expected):
    with pytest.raises(expected):
        Student("John Factor").add_grade(course, grade)


def test_course_list_remain_empty_after_bad_grade_input():
    matt_georgy = Student("matt_georgy")
    with pytest.raises(InvalidGrade):
        matt_georgy.add_grade("math", 120)

    assert matt_georgy.list_course() == []

    with pytest.raises(InvalidCourse):
        matt_georgy.add_grade("  ", 100)

    assert matt_georgy.list_course() == []


def test_course_average():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    tony_stark = Student("Tony Stark")
    tony_stark.add_grade("english", 90)
    assert matt_georgy.course_average("   Math     ") == pytest.approx(73.25)
    assert tony_stark.course_average("english") == 90
    with pytest.raises(InvalidCourse):
        matt_georgy.course_average("")
    with pytest.raises(InvalidCourse):
        matt_georgy.course_average("English")


def test_list_course():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("History", 77)
    tony_stark = Student("Tony Stark")
    assert matt_georgy.list_course() == ["math", "english", "history"]
    assert tony_stark.list_course() == []


def test_list_course_unchanged():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("History", 77)
    assert matt_georgy.list_course() == ["math", "english", "history"]
    courses = matt_georgy.list_course()
    courses.append("science")
    assert matt_georgy.list_course() == ["math", "english", "history"]


def test_overall_average():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("History", 77)
    assert matt_georgy.overall_average() == pytest.approx(78.375)
    with pytest.raises(NoGrades):
        Student("Tony Stark").overall_average()


# Course class tests


def student_builder(name, grades):
    student = Student(name)
    for course, grade in grades:
        student.add_grade(course, grade)
    return student


def test_course_name():
    math = Course("  Math")
    assert math.name == "math"


@pytest.mark.parametrize(
    "name, expected",
    [
        ("", ValueError),
        ("    ", ValueError),
        (100, AttributeError),
        (True, AttributeError),
        (None, AttributeError),
    ],
)
def test_course_name_error(name, expected):
    with pytest.raises(expected):
        Course(name)


def test_course_roster():
    math = Course("Math")
    assert len(math._roster) == 0
    matthew = student_builder("Matthew Gardner", [("Math", 90)])
    math.enroll(matthew)
    assert len(math._roster) == 1
    assert math.current_students() == [matthew]


def test_enrollment_with_no_grades():
    math = Course("Math")
    matthew = Student("Matthew Gardner")
    with pytest.raises(InvalidEnrollment):
        math.enroll(matthew)


def test_enrollment_of_student_without_the_valid_course():
    math = Course("Math")
    john = student_builder("John Berkley", [("English", 100)])
    with pytest.raises(InvalidEnrollment):
        math.enroll(john)


def test_duplicate_enrollment():
    math = Course("Math")
    matthew = student_builder("Matthew Gardner", [("math", 95)])
    math.enroll(matthew)
    with pytest.raises(InvalidEnrollment):
        math.enroll(matthew)


@pytest.mark.parametrize(
    "input, expected",
    [(None, InvalidEnrollment), ("Matthew Gardner", InvalidEnrollment)],
)
def test_empty_enrollment(input, expected):
    math = Course("Math")
    with pytest.raises(expected):
        math.enroll(input)


def test_class_average():
    math = Course("Math")
    matthew = student_builder("Matthew Gardner", [("math", 100)])
    tony = student_builder("Tony Stark", [("math", 80)])
    math.enroll(matthew)
    math.enroll(tony)
    assert math.class_average() == 90

    """ Test that ensures class average takes average of course average from student class method"""
    english = Course("English")
    bob = student_builder("Bob", [("english", 50)])
    steve = student_builder(
        "steve",
        [("english", 100), ("english", 100), ("english", 100), ("english", 100)],
    )
    english.enroll(bob)
    english.enroll(steve)
    assert english.class_average() == 75


@pytest.mark.parametrize(
    "name1, grades1, name2, grades2, expected",
    [
        (
            "Tony",
            [("english", 100)],
            "Bob",
            [("english", 90)],
            ["Tony"],
        ),
        (
            "Tony",
            [("english", 90)],
            "Bob",
            [("english", 100)],
            ["Bob"],
        ),
        (
            "Tony",
            [("english", 90)],
            "Bob",
            [("english", 90)],
            ["Tony", "Bob"],
        ),
        (
            "Tony",
            [("english", 71.5), ("english", 70)],
            "Bob",
            [("english", 71.5), ("english", 70)],
            ["Tony", "Bob"],
        ),
    ],
)
def test_top_student(name1, grades1, name2, grades2, expected):
    english = Course("English")
    tony = student_builder(name1, grades1)
    bob = student_builder(name2, grades2)
    english.enroll(tony)
    english.enroll(bob)
    assert [s.name for s in english.top_student()] == expected


def test_top_student_with_only_one_student():
    english = Course("English")
    tony = student_builder("Tony Stark", [("english", 90)])
    english.enroll(tony)
    assert english.top_student() == [tony]


def test_top_student_empty_course():
    english = Course("English")
    with pytest.raises(NoStudentsEnrolled):
        english.top_student()


def test_remove_student():
    english = Course("English")
    tony = student_builder("Tony Stark", [("english", 90)])
    english.enroll(tony)
    assert english.current_students() == [tony]
    english.remove_student(tony)
    assert english.current_students() == []
    assert str(tony) == "Student Name: Tony Stark \n Grades: {'english': [90]}"


def test_current_students_method():
    english = Course("English")
    tony = student_builder("Tony Stark", [("english", 90)])
    matthew = student_builder("Matthew Gardner", [("english", 100)])
    english.enroll(tony)
    english.enroll(matthew)

    copy_list = english.current_students()
    bob = student_builder("Bob", [("english", 75)])
    copy_list.append(bob)
    assert copy_list == [tony, matthew, bob]
    assert english._roster == [tony, matthew]


def test_report():
    english = Course("English")
    tony = student_builder("Tony Stark", [("english", 90.355)])
    matthew = student_builder("Matthew Gardner", [("english", 100)])
    english.enroll(tony)
    english.enroll(matthew)
    assert (
        english.report()
        == "english Report:" + "\n  -Tony Stark: 90.36" + "\n  -Matthew Gardner: 100.00"
    )


def test_str_course():
    english = Course("English")
    tony = student_builder("Tony Stark", [("english", 90.355)])
    matthew = student_builder("Matthew Gardner", [("english", 100)])
    english.enroll(tony)
    english.enroll(matthew)
    assert str(english) == "english: 2 students"


def test_remove_student_that_is_not_enrolled():
    english = Course("English")
    tony = student_builder("Tony Stark", [("english", 90.355)])
    with pytest.raises(StudentDoesNotExistInCourse):
        english.remove_student(tony)


# Test GradeBook


def test_add_student():
    year_12 = GradeBook()
    year_12.add("  Tony Stark   ")


# Test Helper Functions
@pytest.mark.parametrize(
    "grade, expected",
    [
        (100, "A"),
        (99.99, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
    ],
)
def test_letter_grade(grade, expected):
    assert letter_grade(grade) == expected


def test_letter_grade_error():
    with pytest.raises(InvalidGrade):
        letter_grade(101)
    with pytest.raises(InvalidGrade):
        letter_grade(-1)
