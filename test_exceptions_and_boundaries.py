"""Exception tests (bad input is rejected with the right error) and boundary tests (values at the edges)."""
import unittest

import path_setup  # noqa: F401
from attendance import record_attendance
from config import ATTENDANCE_MINIMUM
from errors import (DuplicateStudentError, InvalidInputError, InvalidMarksError,
                    InvalidRollNumberError, NoMarksError, StudentNotFoundError, StudentRecordError)
from marks import (calculate_average, calculate_grade, has_passed, highest_and_lowest, set_mark,
                   set_marks)
from records import add_student, delete_student, search_by_name, search_student, update_student
from validation import (validate_date, validate_marks, validate_name, validate_roll_number,
                        validate_status, validate_subject)
from attendance import attendance_status
from datetime import date, timedelta


def student_with(marks=None, days=None):
    return {"roll_number": "S1", "name": "Test", "department": "CS", "email": "",
            "marks": dict(marks or {}), "attendance": dict(days or {})}


class ExceptionTests(unittest.TestCase):
    def test_invalid_marks(self):
        """Text, blank, None, True, NaN, infinity, negative and over-100 marks raise InvalidMarksError."""
        for bad in ("abc", "", None, True, float("nan"), float("inf"), -1, 100.5, "1e999"):
            with self.subTest(marks=bad), self.assertRaises(InvalidMarksError):
                validate_marks(bad)

    def test_incorrect_roll_numbers(self):
        """Empty, short, long, spaced and symbol roll numbers raise InvalidRollNumberError."""
        for bad in ("", "   ", None, "S1", "S 101", "S-101", "S/101", "S101!", "A" * 16):
            with self.subTest(roll=bad), self.assertRaises(InvalidRollNumberError):
                validate_roll_number(bad)

    def test_missing_student_is_different_from_bad_roll_number(self):
        """'S999' (well formed, not registered) -> StudentNotFoundError; 'S!' -> InvalidRollNumberError."""
        with self.assertRaises(StudentNotFoundError):
            search_student({}, "S999")
        with self.assertRaises(InvalidRollNumberError):
            search_student({}, "S!")

    def test_missing_student_in_every_record_operation(self):
        """search, update and delete of an unknown roll number all raise StudentNotFoundError."""
        for call in (lambda: search_student({}, "S999"), lambda: update_student({}, "S999", name="Aa Bb"),
                     lambda: delete_student({}, "S999")):
            with self.assertRaises(StudentNotFoundError):
                call()

    def test_all_errors_share_one_base_class(self):
        """The menu can catch StudentRecordError for every error the program raises on purpose."""
        for error in (InvalidMarksError, InvalidRollNumberError, InvalidInputError,
                      StudentNotFoundError, DuplicateStudentError, NoMarksError):
            self.assertTrue(issubclass(error, StudentRecordError))

    def test_no_marks(self):
        """Average, result and highest/lowest of a student without marks raise NoMarksError."""
        s = student_with()
        for call in (calculate_average, has_passed, highest_and_lowest):
            with self.assertRaises(NoMarksError):
                call(s)

    def test_mismatched_subjects_and_marks(self):
        """Two subjects with one mark are rejected and nothing is stored."""
        s = student_with()
        with self.assertRaises(InvalidInputError):
            set_marks(s, ["Python", "DBMS"], ["80"])
        with self.assertRaises(InvalidInputError):
            set_marks(s, [], [])
        self.assertEqual(s["marks"], {})

    def test_one_bad_mark_stores_nothing(self):
        """If the second mark is invalid the first is not stored either."""
        s = student_with()
        with self.assertRaises(InvalidMarksError):
            set_marks(s, ["Python", "DBMS"], ["80", "abc"])
        self.assertEqual(s["marks"], {})

    def test_failed_update_changes_nothing(self):
        """A bad email stops the update; name and department stay as they were."""
        students = {}
        add_student(students, "S101", "Asha Patil", "CS")
        with self.assertRaises(InvalidInputError):
            update_student(students, "S101", name="New Name", department="Physics", email="bad")
        self.assertEqual((students["S101"]["name"], students["S101"]["department"]), ("Asha Patil", "CS"))

    def test_invalid_other_values(self):
        """Bad names, subjects, dates and attendance status are rejected."""
        for call in (lambda: validate_name("123"), lambda: validate_name(""), lambda: validate_subject("!!"),
                     lambda: validate_subject(""), lambda: validate_date("12/11/2026"),
                     lambda: validate_date("2026-13-01"), lambda: validate_status("X"),
                     lambda: validate_status(""), lambda: search_by_name({}, "  ")):
            with self.assertRaises(InvalidInputError):
                call()

    def test_future_date_rejected(self):
        """Attendance cannot be recorded for tomorrow."""
        tomorrow = (date.today() + timedelta(days=1)).isoformat()
        with self.assertRaises(InvalidInputError):
            record_attendance(student_with(), tomorrow, "P")

    def test_invalid_average_for_grade(self):
        """calculate_grade rejects averages outside 0-100 and non-numbers."""
        for bad in (-1, 100.1, "x", None, True):
            with self.subTest(average=bad), self.assertRaises(InvalidMarksError):
                calculate_grade(bad)


class BoundaryTests(unittest.TestCase):
    def test_marks_boundaries(self):
        """0 and 100 are valid; -0.01 and 100.01 are not."""
        self.assertEqual((validate_marks(0), validate_marks(100)), (0.0, 100.0))
        for bad in (-0.01, 100.01):
            with self.assertRaises(InvalidMarksError):
                validate_marks(bad)

    def test_roll_number_length_boundaries(self):
        """3 and 15 characters are valid; 2 and 16 are not."""
        self.assertEqual(len(validate_roll_number("ABC")), 3)
        self.assertEqual(len(validate_roll_number("A" * 15)), 15)
        for bad in ("AB", "A" * 16):
            with self.assertRaises(InvalidRollNumberError):
                validate_roll_number(bad)

    def test_grade_boundaries(self):
        """Each cut-off belongs to the higher grade: 90 O, 89.99 A+, 80 A+, 79.99 A, 70 A, 69.99 B, 60 B, 59.99 C, 50 C, 49.99 D, 40 D, 39.99 F."""
        points = (90, 89.99, 80, 79.99, 70, 69.99, 60, 59.99, 50, 49.99, 40, 39.99, 0, 100)
        self.assertEqual([calculate_grade(p) for p in points],
                         ["O", "A+", "A+", "A", "A", "B", "B", "C", "C", "D", "D", "F", "F", "O"])

    def test_pass_mark_boundary(self):
        """A subject with exactly 40 passes; 39.99 fails."""
        self.assertTrue(has_passed(student_with({"A": 40})))
        self.assertFalse(has_passed(student_with({"A": 39.99})))

    def test_attendance_boundary(self):
        """Exactly 75% is Satisfactory; 3 of 5 days (60%) and 74 of 100 days (74%) are Low."""
        def status(present, total):
            days = {f"d{i}": "P" if i < present else "A" for i in range(total)}
            return attendance_status(student_with(days=days))
        self.assertEqual(ATTENDANCE_MINIMUM, 75.0)
        self.assertEqual((status(3, 4), status(3, 5), status(74, 100), status(75, 100)),
                         ("Satisfactory", "Low", "Low", "Satisfactory"))

    def test_name_and_subject_length_boundaries(self):
        """A 50-character name and 30-character subject are valid; one more character is not."""
        validate_name("A" * 50)
        validate_subject("S" * 30)
        with self.assertRaises(InvalidInputError):
            validate_name("A" * 51)
        with self.assertRaises(InvalidInputError):
            validate_subject("S" * 31)

    def test_single_subject_and_single_student(self):
        """The smallest realistic data still works: one student, one subject."""
        students = {}
        s = add_student(students, "ABC", "One Student", "CS")
        set_mark(s, "Python", 0)
        self.assertEqual(calculate_average(s), 0)
        self.assertEqual(calculate_grade(calculate_average(s)), "F")


if __name__ == "__main__":
    unittest.main(verbosity=2)
