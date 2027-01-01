import student_manager
from student_manager import add_student, update_student


def setup_function():
    student_manager.students.clear()


def test_update_existing_student_name():
    add_student("Ali", 101)
    result = update_student(101, new_name="Ali Updated")
    assert result == "Student updated successfully"
    assert student_manager.students[0]["name"] == "Ali Updated"
    assert student_manager.students[0]["id"] == 101


def test_update_existing_student_id_and_name():
    add_student("Sara", 102)
    result = update_student(102, new_name="Sara Ben", new_student_id=202)
    assert result == "Student updated successfully"
    assert student_manager.students[0] == {"name": "Sara Ben", "id": 202}


def test_update_non_existent_student():
    add_student("Omar", 103)
    result = update_student(999, new_name="Ghost")
    assert result == "Student not found"