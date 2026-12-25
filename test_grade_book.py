import pytest

from grade_tracker import DuplicateStudent, GradeBook, StudentNotFound


def test_add_student():
    year_12 = GradeBook()
    year_12.add("  Tony Stark   ")
    assert year_12.list_students() == ["Tony Stark"]


def test_add_error():
    year_12 = GradeBook()
    year_12.add("  Tony Stark   ")
    with pytest.raises(ValueError):
        year_12.add("")
    with pytest.raises(DuplicateStudent):
        year_12.add("Tony Stark")


def test_find():
    year_12 = GradeBook()
    year_12.add("  Tony Stark   ")
    assert str(year_12.find("Tony Stark")) == "Student Name: Tony Stark \n Grades: {}"
    assert (
        str(year_12.find("    Tony Stark    "))
        == "Student Name: Tony Stark \n Grades: {}"
    )


def test_find_error():
    year_12 = GradeBook()
    with pytest.raises(StudentNotFound):
        year_12.find("Tony Stark")
