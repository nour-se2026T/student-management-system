
import unittest

import student_manager


class TestStudentManager(unittest.TestCase):

    def setUp(self):
        student_manager.students.clear()

    def test_add_student(self):
        result = student_manager.add_student("Sara", 123)

        self.assertEqual(result, "Student added successfully!")
        self.assertEqual(len(student_manager.students), 1)

    def test_list_students(self):
        student_manager.add_student("Sara", 123)

        result = student_manager.list_students()

        self.assertEqual(result, [{"name": "Sara", "id": 123}])


if __name__ == "__main__":
    unittest.main()
