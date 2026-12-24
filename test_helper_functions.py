import pytest

from grade_tracker import InvalidGrade, letter_grade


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
