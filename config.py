"""Settings shared by all modules: folders, file names and grading rules."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
REPORTS_DIR = ROOT_DIR / "reports"

STUDENTS_FILE = "students.csv"
MARKS_FILE = "marks.csv"
ATTENDANCE_FILE = "attendance.csv"

STUDENT_COLUMNS = ["roll_number", "name", "department", "email"]
MARKS_COLUMNS = ["roll_number", "subject", "marks"]
ATTENDANCE_COLUMNS = ["roll_number", "date", "status"]

MIN_MARKS = 0
MAX_MARKS = 100
PASS_MARK = 40                 # every subject must reach this
ATTENDANCE_MINIMUM = 75.0      # percent
ROLL_MIN_LENGTH = 3
ROLL_MAX_LENGTH = 15

# (minimum average, grade) from the highest band to the lowest
GRADE_BANDS = [(90, "O"), (80, "A+"), (70, "A"), (60, "B"), (50, "C"), (40, "D")]
LOWEST_GRADE = "F"
