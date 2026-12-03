from grade_tracker import Student


def test_student_name():
    matthew = Student(" Matthew Border")
    assert matthew.name == "Matthew Border"
