students = []


def add_student(name, student_id):
    student = {
        "name": name,
        "id": student_id
    }
    students.append(student)
    return "Student added successfully"


def list_students():
    return students
def update_student(student_id, new_name=None, new_student_id=None):
    for student in students:
        if student["id"] == student_id:
            if new_name is not None:
                student["name"] = new_name
            if new_student_id is not None:
                student["id"] = new_student_id
            return "Student updated successfully"
    return "Student not found"