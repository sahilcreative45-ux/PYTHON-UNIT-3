"""Unit tests (one function at a time) and module tests (the functions of a module working together)."""
import unittest

import path_setup  # noqa: F401
from attendance import attendance_percentage, attendance_status, attendance_summary, record_attendance
from errors import DuplicateStudentError, StudentNotFoundError
from marks import (calculate_average, calculate_grade, class_statistics, has_passed,
                   highest_and_lowest, rank_students, set_mark, set_marks)
from records import (add_student, delete_student, list_students, search_by_name,
                     search_student, update_student)
from reports import generate_class_report, generate_report
from sample_data import build_sample_students
from validation import (validate_date, validate_department, validate_email, validate_marks,
                        validate_name, validate_roll_number, validate_status, validate_subject)


def student_with(marks=None, days=None):
    """A bare student record for the calculations."""
    record = {"roll_number": "S1", "name": "Test", "department": "CS", "email": "",
              "marks": dict(marks or {}), "attendance": dict(days or {})}
    return record


class UnitValidationTests(unittest.TestCase):
    def test_roll_number_is_trimmed_and_uppercased(self):
        """' s101 ' becomes 'S101'."""
        self.assertEqual(validate_roll_number(" s101 "), "S101")

    def test_name_is_cleaned(self):
        """Extra spaces are collapsed and each word is capitalised."""
        self.assertEqual(validate_name("  asha    PATIL "), "Asha Patil")

    def test_marks_accept_numbers_and_numeric_text(self):
        """85, 85.5 and '72' are all valid marks."""
        self.assertEqual([validate_marks(x) for x in (85, 85.5, "72")], [85.0, 85.5, 72.0])

    def test_email_optional(self):
        """A blank email is allowed; a proper one is kept."""
        self.assertEqual(validate_email(""), "")
        self.assertEqual(validate_email(" a@b.com "), "a@b.com")

    def test_department_and_subject_are_cleaned(self):
        """Spaces are collapsed in departments and subjects."""
        self.assertEqual(validate_department("  AI   &  ML "), "AI & ML")
        self.assertEqual(validate_subject("  Data   Structures "), "Data Structures")

    def test_date_and_status(self):
        """A past ISO date and 'p' are accepted and normalised."""
        self.assertEqual(validate_date(" 2026-11-02 "), "2026-11-02")
        self.assertEqual(validate_status("p"), "P")


class UnitCalculationTests(unittest.TestCase):
    def test_average_by_hand(self):
        """(80 + 90) / 2 = 85."""
        self.assertEqual(calculate_average(student_with({"Python": 80, "DBMS": 90})), 85)

    def test_average_of_four_subjects(self):
        """(88 + 79 + 91 + 84) / 4 = 85.5."""
        self.assertEqual(calculate_average(student_with(
            {"Python": 88, "Mathematics": 79, "DBMS": 91, "Statistics": 84})), 85.5)

    def test_grades(self):
        """One typical average for each grade band."""
        self.assertEqual([calculate_grade(x) for x in (95, 85, 75, 65, 55, 45, 20)],
                         ["O", "A+", "A", "B", "C", "D", "F"])

    def test_pass_requires_every_subject(self):
        """One failed subject (35) makes the result Fail even with a high average."""
        self.assertTrue(has_passed(student_with({"A": 40, "B": 100})))
        self.assertFalse(has_passed(student_with({"A": 35, "B": 100})))

    def test_highest_and_lowest(self):
        """max() and min() pick the best and weakest subjects."""
        best, worst = highest_and_lowest(student_with({"Python": 70, "DBMS": 95, "Maths": 40}))
        self.assertEqual((best, worst), (("DBMS", 95), ("Maths", 40)))

    def test_attendance_percentage_by_hand(self):
        """3 present out of 4 days = 75%."""
        days = {"2026-11-02": "P", "2026-11-03": "P", "2026-11-04": "A", "2026-11-05": "P"}
        self.assertEqual(attendance_percentage(student_with(days=days)), 75.0)

    def test_attendance_with_no_days(self):
        """No records gives 0% and the status 'No records'."""
        s = student_with()
        self.assertEqual((attendance_percentage(s), attendance_status(s)), (0.0, "No records"))


class ModuleRecordsTests(unittest.TestCase):
    def setUp(self):
        self.students = {}
        add_student(self.students, "s101", "asha patil", "Computer Science", "asha@x.edu")
        add_student(self.students, "S102", "Rohan Deshmukh", "Data Science")

    def test_add_and_search(self):
        """A registered student is found; the roll number is stored in upper case."""
        self.assertEqual(search_student(self.students, " S101 ")["name"], "Asha Patil")
        self.assertEqual(len(self.students), 2)

    def test_search_by_name_partial(self):
        """'deshm' finds Rohan Deshmukh, case-insensitively."""
        self.assertEqual([s["roll_number"] for s in search_by_name(self.students, "DESHM")], ["S102"])

    def test_update_changes_only_the_given_fields(self):
        """Updating the department keeps name and email."""
        update_student(self.students, "S101", department="AI & ML")
        s = self.students["S101"]
        self.assertEqual((s["name"], s["department"], s["email"]), ("Asha Patil", "AI & ML", "asha@x.edu"))

    def test_delete_removes_the_record(self):
        """After deletion the student cannot be found."""
        removed = delete_student(self.students, "S102")
        self.assertEqual(removed["name"], "Rohan Deshmukh")
        with self.assertRaises(StudentNotFoundError):
            search_student(self.students, "S102")

    def test_list_is_sorted(self):
        """Students are listed in roll-number order."""
        add_student(self.students, "A001", "Zed Alpha", "CS")
        self.assertEqual([s["roll_number"] for s in list_students(self.students)], ["A001", "S101", "S102"])

    def test_duplicate_rejected(self):
        """The same roll number cannot be registered twice (case does not matter)."""
        with self.assertRaises(DuplicateStudentError):
            add_student(self.students, "s101", "Someone Else", "CS")


class ModuleMarksTests(unittest.TestCase):
    def test_set_marks_pairs_subjects_with_marks(self):
        """zip() pairs 'Python, DBMS' with '80, 90'."""
        s = student_with()
        set_marks(s, ["Python", "DBMS"], ["80", "90"])
        self.assertEqual(s["marks"], {"Python": 80.0, "DBMS": 90.0})

    def test_subject_names_ignore_case(self):
        """Entering 'python' after 'Python' corrects the same subject."""
        s = student_with()
        set_mark(s, "Python", 50)
        set_mark(s, "python", 60)
        self.assertEqual(s["marks"], {"Python": 60.0})

    def test_ranking_with_a_tie(self):
        """Averages 90, 80, 80, 70 are ranked 1, 2, 2, 4."""
        students = {}
        for roll, mark in (("S01", 90), ("S02", 80), ("S03", 80), ("S04", 70)):
            set_mark(add_student(students, roll, "Test Name", "CS"), "Python", mark)
        self.assertEqual([(r, s["roll_number"]) for r, s, _ in rank_students(students)],
                         [(1, "S01"), (2, "S02"), (2, "S03"), (4, "S04")])

    def test_class_statistics_by_hand(self):
        """Averages 90, 70, 50: class average 70, grades O/A/C, all pass."""
        students = {}
        for roll, name, mark in (("S01", "Aaa", 90), ("S02", "Bbb", 70), ("S03", "Ccc", 50)):
            set_mark(add_student(students, roll, name, "CS"), "Python", mark)
        add_student(students, "S04", "Ddd", "CS")      # no marks: counted as a student, not in the average
        stats = class_statistics(students)
        self.assertEqual((stats["students"], stats["with_marks"]), (4, 3))
        self.assertEqual(stats["class_average"], 70)
        self.assertEqual((stats["highest"], stats["lowest"]), (("Aaa", 90), ("Ccc", 50)))
        self.assertEqual(stats["grades"], {"O": 1, "A": 1, "C": 1})
        self.assertEqual((stats["passed"], stats["failed"]), (3, 0))

    def test_empty_class_statistics(self):
        """No students gives None instead of a division error."""
        stats = class_statistics({})
        self.assertEqual((stats["class_average"], stats["highest"]), (None, None))


class ModuleAttendanceTests(unittest.TestCase):
    def test_recording_and_summary(self):
        """Present, present, absent, present gives (3, 4, 75.0, 'Satisfactory'); one more absence makes it Low."""
        s = student_with()
        for day, status in (("2026-11-02", "P"), ("2026-11-03", "P"), ("2026-11-04", "A"), ("2026-11-05", "P")):
            record_attendance(s, day, status)
        self.assertEqual(attendance_summary(s), (3, 4, 75.0, "Satisfactory"))
        record_attendance(s, "2026-11-06", "A")
        self.assertEqual(attendance_summary(s)[3], "Low")

    def test_same_date_is_corrected(self):
        """Recording the same date again replaces the earlier entry."""
        s = student_with()
        record_attendance(s, "2026-11-02", "A")
        record_attendance(s, "2026-11-02", "P")
        self.assertEqual(s["attendance"], {"2026-11-02": "P"})


class ModuleReportTests(unittest.TestCase):
    def setUp(self):
        self.students = build_sample_students()

    def test_report_card_contents(self):
        """Vikram's card shows total 176 of 400, average 44.00, grade D, Fail, attendance 50%."""
        text = generate_report(self.students["S104"])
        for expected in ("Vikram Shinde", "Total marks : 176 out of 400", "Average     : 44.00",
                         "Highest     : DBMS (52)", "Lowest      : Mathematics (38)",
                         "Grade       : D", "Result      : Fail", "50.0% (5 of 10 days) - Low"):
            self.assertIn(expected, text)

    def test_report_without_marks(self):
        """A new student's report card says there are no marks instead of failing."""
        students = {}
        add_student(students, "S900", "New Student", "CS")
        self.assertIn("No marks recorded.", generate_report(students["S900"]))

    def test_class_report_contents(self):
        """Sample class: average 64.91, 6 passed and 2 failed, topper Sneha, low attendance S104 S107 S108."""
        text = generate_class_report(self.students)
        for expected in ("Class average   : 64.91", "Passed / Failed : 6 / 2",
                         "Highest average : Sneha Kulkarni (93.25)", "S104, S107, S108"):
            self.assertIn(expected, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
