# Student Management System

A simple Student Management System built with Python.

## Project Description

Student Management System is a simple Python application designed to manage student information through a command-line interface.

## Team Members and Responsibilities

- **Sekhri Nour Elhouda:** Add Student and List Students features.
- **Laifaoui Bouchra:** Update Student feature.
- **Ghaoui Ikram:** Delete Student feature.

## Features

- Add a student.
- Display the list of students.
- Update student information.
- Delete a student.

## Programming Language

- Python 3.12

## How to Run

Run the following command:

```bash
python main.py
```

## Project Structure

- `main.py`: Main application file.
- `student_manager.py`: Student management functions.
- `tests/`: Contains unit tests.
- `.github/workflows/python-tests.yml`: GitHub Actions CI workflow.
- `.gitignore`: Files excluded from Git tracking.

## Testing

Unit tests are located in the `tests/` directory.

To run the tests locally, use:

```bash
python -m unittest discover -s tests -v
```

## Code Quality

Ruff is used to check Python code quality.

Run the following command:

```bash
ruff check .
```

## CI/CD

GitHub Actions automatically runs code quality checks using Ruff and unit tests when code is pushed to the main branch or when a pull request is opened towards main.
