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
