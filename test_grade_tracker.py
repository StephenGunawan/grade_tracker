import pytest

from grade_tracker import Student


def test_student_name():
    matthew = Student(" Matthew Border ")
    assert matthew.name == "Matthew Border"
    with pytest.raises(ValueError):
        Student("  ")
    with pytest.raises(ValueError):
        Student("")
    with pytest.raises(AttributeError):
        Student(1234567)
