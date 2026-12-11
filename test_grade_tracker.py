import pytest

from grade_tracker import InvalidCourse, InvalidGrade, Student, letter_grade


def test_student_name():
    matthew = Student(" Matthew Border ")
    assert matthew.name == "Matthew Border"
    with pytest.raises(ValueError):
        Student("  ")
    with pytest.raises(ValueError):
        Student("")
    with pytest.raises(AttributeError):
        Student(1234567)
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("History", 77)

    assert (
        str(matt_georgy)
        == "Student Name: Matt Georgy \n Grades: {'math': [75, 71.5], 'english': [90, 90], 'history': [77]}"
    )


def test_add_grade():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade(" math", 0)
    matt_georgy.add_grade("math ", 100)
    robert_forger = Student("Robert Forger")
    robert_forger.add_grade("math ", 71.5)
    assert matt_georgy.grade_course == {"math": [75, 0, 100]}
    assert robert_forger.grade_course == {"math": [71.5]}


@pytest.mark.parametrize(
    "course, grade, expected",
    [
        ("", "", pytest.raises(InvalidCourse)),
        ("Math", "", pytest.raises(InvalidGrade)),
        ("", 70, pytest.raises(InvalidCourse)),
        ("   ", 10, pytest.raises(InvalidCourse)),
        ("Math", "Math", pytest.raises(InvalidGrade)),
        (75, 75, pytest.raises(AttributeError)),
        (None, 75, pytest.raises(AttributeError)),
        ("math", True, pytest.raises(InvalidGrade)),
        ("math", float("nan"), pytest.raises(InvalidGrade)),
        ("math", -1, pytest.raises(InvalidGrade)),
        ("math", 100.2, pytest.raises(InvalidGrade)),
        ("math", float("inf"), pytest.raises(InvalidGrade)),
        ("math", None, pytest.raises(InvalidGrade)),
        ("math", 150, pytest.raises(InvalidGrade)),
    ],
)
def test_bad_grades(course, grade, expected):
    with expected:
        assert Student("John Factor").add_grade(course, grade)


def test_course_average():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    assert matt_georgy.course_average("   Math     ") == 73.25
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


def test_overall_average():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("History", 77)
    assert matt_georgy.overall_average() == 78.375
    with pytest.raises(InvalidGrade):
        Student("Tony Stark").overall_average()


# Test Helper Functions


def test_letter_grade():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    matt_georgy.add_grade("math ", 71.5)
    matt_georgy.add_grade("English", 90)
    matt_georgy.add_grade("History", 77)
    assert letter_grade(matt_georgy.overall_average()) == "C"
