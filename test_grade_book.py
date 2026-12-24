import pytest

from grade_tracker import DuplicateStudent, GradeBook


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
