"""Integration tests: scripted keyboard sessions through the real menu, using temporary folders."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import path_setup  # noqa: F401
from menu import run


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.data = self.root / "data"
        self.reports = self.root / "reports"

    def tearDown(self):
        self._tmp.cleanup()

    def session(self, inputs, data=None):
        out = io.StringIO()
        with patch("builtins.input", side_effect=inputs), contextlib.redirect_stdout(out):
            run(data or self.data, self.reports)
        return out.getvalue()

    def test_full_workflow_and_persistence(self):
        """Register, enter marks, average, attendance, report, report card - then a second run still has it all."""
        first = self.session([
            "1", "s201", "Test Student", "Data Science", "t@x.edu",
            "7", "S201", "Python, DBMS", "80, 90",
            "8", "S201",
            "9", "S201", "2026-11-02", "P",
            "9", "S201", "2026-11-03", "A",
            "10", "S201",
            "11", "S201",
            "0"])
        self.assertIn("Student S201 - Test Student registered.", first)
        self.assertIn("Marks recorded for 2 subject(s).", first)
        self.assertIn("Average: 85.00 | Grade: A+ | Result: Pass", first)
        self.assertIn("Attendance  : 50.0% (1 of 2 days) - Low", first)
        self.assertTrue((self.reports / "S201_report_card.txt").exists())
        second = self.session(["10", "S201", "0"])
        self.assertIn("Loaded 1 student record(s)", second)
        self.assertIn("Average     : 85.00", second)

    def test_invalid_menu_choices_do_not_stop_the_program(self):
        """Letters, an unknown number, a blank line and a negative number are rejected; Exit still works."""
        out = self.session(["abc", "99", "", "-1", "0"])
        self.assertEqual(out.count("Invalid choice"), 4)
        self.assertIn("Thank you for using the system.", out)

    def test_errors_do_not_stop_the_program(self):
        """Bad roll number, missing student, bad marks and mismatched counts each give a message and the menu returns."""
        self.session(["1", "S101", "Asha Patil", "CS", "", "0"])
        out = self.session(["2", "S!", "2", "S999", "7", "S101", "Python", "abc",
                            "7", "S101", "Python,DBMS", "80", "8", "S101", "0"])
        self.assertIn("Incorrect roll number 'S!'", out)
        self.assertIn("No student found with roll number S999.", out)
        self.assertIn("Marks must be a number, not 'abc'.", out)
        self.assertIn("Got 2 subject(s) but 1 mark(s).", out)
        self.assertIn("No marks recorded for S101.", out)
        self.assertIn("Thank you for using the system.", out)

    def test_missing_files_at_start(self):
        """Starting with no data folder creates the files, warns, and the program works."""
        out = self.session(["6", "0"])
        self.assertEqual(out.count("was missing - a new empty file was created."), 3)
        self.assertIn("No students registered.", out)
        self.assertTrue((self.data / "students.csv").exists())

    def test_damaged_rows_are_reported_and_backed_up(self):
        """A bad row in students.csv is skipped with a warning, the good row loads, and a .bad copy is kept."""
        self.data.mkdir()
        (self.data / "students.csv").write_text(
            "roll_number,name,department,email\nS101,Asha Patil,CS,\nS!,Bad Row,CS,\n", encoding="utf-8")
        out = self.session(["6", "0"])
        self.assertIn("students.csv line 3", out)
        self.assertIn("Total students: 1", out)
        self.assertTrue((self.data / "students.csv.bad").exists())

    def test_update_and_delete_are_saved(self):
        """An update and a confirmed delete both survive a restart; an invalid update changes nothing."""
        self.session(["1", "S101", "Asha Patil", "CS", "", "1", "S102", "Rohan Deshmukh", "CS", "", "0"])
        bad = self.session(["4", "S101", "", "", "not-an-email", "0"])
        self.assertIn("Invalid email address", bad)
        self.session(["4", "S101", "Asha P Patil", "", "", "5", "S102", "n", "5", "S102", "y", "0"])
        out = self.session(["6", "0"])
        self.assertIn("Asha P Patil", out)
        self.assertIn("Total students: 1", out)

    def test_duplicate_registration_is_rejected(self):
        """Registering a roll number twice shows an error and keeps one record."""
        out = self.session(["1", "S101", "Asha Patil", "CS", "", "1", "s101", "Other One", "CS", "", "6", "0"])
        self.assertIn("already exists", out)
        self.assertIn("Total students: 1", out)

    def test_sample_data_class_report_and_saved_file(self):
        """Loading the sample data and saving the class report writes class_report.txt."""
        out = self.session(["15", "12", "y", "0"])
        self.assertIn("Sample data loaded and saved: 8 students.", out)
        self.assertIn("Class average   : 64.91", out)
        self.assertIn("Sneha Kulkarni", (self.reports / "class_report.txt").read_text(encoding="utf-8"))

    def test_reload_discards_unsaved_memory_changes_only(self):
        """Option 14 reloads what is on disk (here: the 8 sample students)."""
        self.session(["15", "0"])
        out = self.session(["14", "0"])
        self.assertIn("Loaded 8 student(s).", out)

    def test_unwritable_data_folder_keeps_the_program_alive(self):
        """If the data folder cannot be created the program warns and still lets the user exit."""
        blocker = self.root / "blocker"
        blocker.write_text("x")
        out = self.session(["1", "S101", "Asha Patil", "CS", "", "6", "0"], data=blocker)
        self.assertIn("could not load saved data", out)
        self.assertIn("the record was not saved to disk", out)
        self.assertIn("Total students: 1", out)

    def test_search_by_name_and_list(self):
        """Searching by part of a name finds the student; the list shows the total."""
        self.session(["15", "0"])
        out = self.session(["3", "kulk", "6", "0"])
        self.assertIn("S103 - Sneha Kulkarni", out)
        self.assertIn("Total students: 8", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
