import pytest

from grade_tracker import InvalidCourse, InvalidGrade, Student


def test_student_name():
    matthew = Student(" Matthew Border ")
    assert matthew.name == "Matthew Border"
    with pytest.raises(ValueError):
        Student("  ")
    with pytest.raises(ValueError):
        Student("")
    with pytest.raises(AttributeError):
        Student(1234567)


def test_add_grade():
    matt_georgy = Student("Matt Georgy")
    matt_georgy.add_grade("Math", 75)
    robert_forger = Student("Robert Forger")
    robert_forger.add_grade("math ", 71.5)
    assert matt_georgy.grade_course == {"math": [75]}
    assert robert_forger.grade_course == {"math": [71.5]}
    with pytest.raises(InvalidGrade):
        Student("John Factor").add_grade("", "")
    with pytest.raises(InvalidGrade):
        Student("John Factor").add_grade("Math", "")
    with pytest.raises(InvalidGrade):
        Student("John Factor").add_grade("", 70)
    with pytest.raises(InvalidGrade):
        Student("John Factor").add_grade("  ", 10)
    with pytest.raises(InvalidCourse):
        Student("John Factor").add_grade("Math", "Math")
    with pytest.raises(AttributeError):
        Student("John Factor").add_grade(75, "")
    with pytest.raises(InvalidGrade):
        Student("John Factor").add_grade("Math", 150)
