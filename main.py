
from student_manager import add_student, list_students


def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. List Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            student_id = input("Enter student ID: ")

            result = add_student(name, student_id)
            print(result)

        elif choice == "2":
            students = list_students()

            if not students:
                print("No students found.")
            else:
                for student in students:
                    print(f"Name: {student['name']}, ID: {student['id']}")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
