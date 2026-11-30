"""Record operations. `students` is a dictionary {roll_number: student_record}; a student record is
{"roll_number", "name", "department", "email", "marks": {subject: marks}, "attendance": {date: "P"/"A"}}."""

from errors import DuplicateStudentError, InvalidInputError, StudentNotFoundError
from validation import (validate_department, validate_email, validate_name,
                        validate_roll_number)


def add_student(students, roll_number, name, department, email=""):
    """Register a new student and return the record. Nothing changes if any value is invalid."""
    roll = validate_roll_number(roll_number)
    if roll in students:
        raise DuplicateStudentError(f"A student with roll number {roll} already exists.")
    record = {"roll_number": roll, "name": validate_name(name),
              "department": validate_department(department), "email": validate_email(email),
              "marks": {}, "attendance": {}}
    students[roll] = record
    return record


def search_student(students, roll_number):
    """Return the record for a roll number. A badly formed roll number and a roll number
    that does not exist are different errors."""
    roll = validate_roll_number(roll_number)
    if roll not in students:
        raise StudentNotFoundError(f"No student found with roll number {roll}.")
    return students[roll]


def search_by_name(students, text):
    needle = " ".join(str(text).split()).casefold()
    if not needle:
        raise InvalidInputError("Search text cannot be empty.")
    return [s for s in list_students(students) if needle in s["name"].casefold()]


def update_student(students, roll_number, name=None, department=None, email=None):
    """Change name, department and/or email (None keeps the current value).
    Every new value is checked before anything is changed."""
    record = search_student(students, roll_number)
    new_name = record["name"] if name is None else validate_name(name)
    new_department = record["department"] if department is None else validate_department(department)
    new_email = record["email"] if email is None else validate_email(email)
    record["name"], record["department"], record["email"] = new_name, new_department, new_email
    return record


def delete_student(students, roll_number):
    """Remove a student (with their marks and attendance) and return the removed record."""
    record = search_student(students, roll_number)
    return students.pop(record["roll_number"])


def list_students(students):
    """All students ordered by roll number."""
    return sorted(students.values(), key=lambda s: s["roll_number"])
