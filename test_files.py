"""File tests: creating, reading, appending, updating and damaged or missing files."""
import csv
import tempfile
import unittest
from pathlib import Path

import path_setup  # noqa: F401
from errors import DataFileError
from marks import set_mark
from records import add_student, delete_student, update_student
from reports import save_class_report, save_report_card
from sample_data import build_sample_students
from storage import append_student_record, ensure_data_files, load_data, save_data


class FileCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.dir = self.root / "data"

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, name, text):
        self.dir.mkdir(parents=True, exist_ok=True)
        (self.dir / name).write_text(text, encoding="utf-8")

    def read(self, name):
        return (self.dir / name).read_text(encoding="utf-8").splitlines()

    def good_students(self):
        self.write("students.csv", "roll_number,name,department,email\nS101,Asha Patil,CS,\n")
        self.write("marks.csv", "roll_number,subject,marks\n")
        self.write("attendance.csv", "roll_number,date,status\n")


class FileStorageTests(FileCase):
    def test_ensure_creates_three_files_with_headers(self):
        """First run: the three files appear with their header rows; a second call creates nothing."""
        created = ensure_data_files(self.dir)
        self.assertEqual(sorted(created), ["attendance.csv", "marks.csv", "students.csv"])
        self.assertEqual(self.read("students.csv"), ["roll_number,name,department,email"])
        self.assertEqual(self.read("marks.csv"), ["roll_number,subject,marks"])
        self.assertEqual(self.read("attendance.csv"), ["roll_number,date,status"])
        self.assertEqual(ensure_data_files(self.dir), [])

    def test_save_and_load_round_trip(self):
        """The 8 sample students come back identical after save_data and load_data."""
        original = build_sample_students()
        save_data(original, self.dir)
        loaded, warnings = load_data(self.dir)
        self.assertEqual(loaded, original)
        self.assertEqual(warnings, [])

    def test_file_contents_are_plain_csv(self):
        """Saved files can be read with the csv module: known rows are present."""
        save_data(build_sample_students(), self.dir)
        self.assertIn("S101,Python,88", self.read("marks.csv"))
        self.assertIn("S104,2026-11-02,P", self.read("attendance.csv"))
        with (self.dir / "students.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual((len(rows), rows[0]["name"]), (8, "Asha Patil"))

    def test_append_adds_one_row_and_keeps_the_rest(self):
        """append_student_record adds a line without disturbing existing lines."""
        save_data(build_sample_students(), self.dir)
        before = self.read("students.csv")
        students = {}
        record = add_student(students, "S900", "New Student", "Data Science", "n@x.edu")
        append_student_record(record, self.dir)
        after = self.read("students.csv")
        self.assertEqual(after[:-1], before)
        self.assertEqual(after[-1], "S900,New Student,Data Science,n@x.edu")

    def test_append_creates_files_when_missing(self):
        """Appending when the data folder does not exist yet creates it."""
        students = {}
        append_student_record(add_student(students, "S900", "New Student", "CS"), self.dir)
        self.assertEqual(len(self.read("students.csv")), 2)

    def test_updates_are_stored(self):
        """A changed name and a corrected mark are still there after reloading."""
        students = build_sample_students()
        save_data(students, self.dir)
        update_student(students, "S101", name="Asha P Patil")
        set_mark(students["S101"], "Python", 99)
        save_data(students, self.dir)
        loaded, _ = load_data(self.dir)
        self.assertEqual((loaded["S101"]["name"], loaded["S101"]["marks"]["Python"]), ("Asha P Patil", 99.0))

    def test_deletion_removes_marks_and_attendance_rows(self):
        """After deleting S101 no file mentions it."""
        students = build_sample_students()
        delete_student(students, "S101")
        save_data(students, self.dir)
        for name in ("students.csv", "marks.csv", "attendance.csv"):
            self.assertFalse(any(line.startswith("S101,") for line in self.read(name)), name)

    def test_no_temporary_files_left(self):
        """Atomic saving leaves no .tmp files behind."""
        save_data(build_sample_students(), self.dir)
        self.assertEqual([p.name for p in self.dir.glob("*.tmp")], [])

    def test_report_card_file(self):
        """A report card is written as reports/<roll>_report_card.txt and can be read back."""
        students = build_sample_students()
        path = save_report_card(students["S103"], self.root / "reports")
        self.assertEqual(path.name, "S103_report_card.txt")
        text = path.read_text(encoding="utf-8")
        self.assertIn("Sneha Kulkarni", text)
        self.assertIn("Grade       : O", text)

    def test_class_report_file(self):
        """The class report is written to reports/class_report.txt."""
        path = save_class_report(build_sample_students(), self.root / "reports")
        self.assertIn("Class average   : 64.91", path.read_text(encoding="utf-8"))

    def test_loading_tolerates_blank_email(self):
        """A student row with an empty email loads normally."""
        self.good_students()
        students, warnings = load_data(self.dir)
        self.assertEqual((students["S101"]["email"], warnings), ("", []))


class ExceptionFileTests(FileCase):
    def test_missing_files_are_created(self):
        """No data folder at all: load_data creates the files, reports it, and returns no students."""
        students, warnings = load_data(self.dir)
        self.assertEqual(students, {})
        self.assertEqual(len([w for w in warnings if "was missing" in w]), 3)
        self.assertTrue((self.dir / "marks.csv").exists())

    def test_one_missing_file_only_recreates_that_file(self):
        """If only marks.csv is missing the students still load."""
        self.good_students()
        (self.dir / "marks.csv").unlink()
        students, warnings = load_data(self.dir)
        self.assertEqual(list(students), ["S101"])
        self.assertEqual(warnings, ["marks.csv was missing - a new empty file was created."])

    def test_wrong_header_is_ignored_and_backed_up(self):
        """A students file with the wrong columns is ignored, copied to .bad, and the program can continue."""
        self.good_students()
        self.write("students.csv", "id,fullname\n1,Asha\n")
        students, warnings = load_data(self.dir)
        self.assertEqual(students, {})
        self.assertTrue(any("does not have the columns" in w for w in warnings))
        self.assertTrue((self.dir / "students.csv.bad").exists())

    def test_binary_file_is_ignored(self):
        """A file that is not text is ignored with a warning instead of crashing."""
        self.good_students()
        (self.dir / "students.csv").write_bytes(b"\xff\xfe\x00\x80 not text")
        students, warnings = load_data(self.dir)
        self.assertEqual(students, {})
        self.assertTrue(any("could not be read" in w for w in warnings))

    def test_bad_marks_row_is_skipped_with_line_number(self):
        """Marks 150 on line 3 are skipped and reported; the valid row on line 2 still loads."""
        self.good_students()
        self.write("marks.csv", "roll_number,subject,marks\nS101,Python,80\nS101,DBMS,150\n")
        students, warnings = load_data(self.dir)
        self.assertEqual(students["S101"]["marks"], {"Python": 80.0})
        self.assertTrue(any("marks.csv line 3" in w for w in warnings))
        self.assertTrue((self.dir / "marks.csv.bad").exists())

    def test_rows_for_unknown_students_are_skipped(self):
        """Marks and attendance for a student who is not in students.csv are skipped."""
        self.good_students()
        self.write("marks.csv", "roll_number,subject,marks\nS999,Python,80\n")
        self.write("attendance.csv", "roll_number,date,status\nS999,2026-11-02,P\n")
        students, warnings = load_data(self.dir)
        self.assertEqual(students["S101"]["marks"], {})
        self.assertEqual(len([w for w in warnings if "unknown student" in w]), 2)

    def test_bad_attendance_rows_are_skipped(self):
        """A bad date and a bad status are skipped; the valid line loads."""
        self.good_students()
        self.write("attendance.csv", "roll_number,date,status\nS101,2026-11-02,P\nS101,not-a-date,P\nS101,2026-11-03,X\n")
        students, warnings = load_data(self.dir)
        self.assertEqual(students["S101"]["attendance"], {"2026-11-02": "P"})
        self.assertEqual(len([w for w in warnings if "row skipped" in w]), 2)

    def test_duplicate_and_invalid_students_are_skipped(self):
        """A repeated roll number and a roll number with a symbol are skipped."""
        self.good_students()
        self.write("students.csv", "roll_number,name,department,email\nS101,Asha Patil,CS,\n"
                                   "S101,Other Person,CS,\nS!2,Bad Roll,CS,\nS103,Good One,CS,\n")
        students, warnings = load_data(self.dir)
        self.assertEqual(sorted(students), ["S101", "S103"])
        self.assertEqual(len([w for w in warnings if "row skipped" in w]), 2)

    def test_blocked_folder_raises_data_file_error(self):
        """When the data 'folder' is really a file, saving, appending and creating files raise DataFileError."""
        blocker = self.root / "blocker"
        blocker.write_text("x")
        students = build_sample_students()
        with self.assertRaises(DataFileError):
            save_data(students, blocker)
        with self.assertRaises(DataFileError):
            append_student_record(students["S101"], blocker)
        with self.assertRaises(DataFileError):
            ensure_data_files(blocker)
        with self.assertRaises(DataFileError):
            save_report_card(students["S101"], blocker)


if __name__ == "__main__":
    unittest.main(verbosity=2)
