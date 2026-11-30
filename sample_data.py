"""Sample data: 8 students, 4 subjects, 10 days of attendance (fixed values, so results never change)."""

from attendance import record_attendance
from marks import set_marks
from records import add_student
from storage import save_data

SUBJECTS = ["Python", "Mathematics", "DBMS", "Statistics"]
STUDENTS = [
    # roll, name, department, email, marks (Python, Mathematics, DBMS, Statistics), attendance P/A for 10 days
    ("S101", "Asha Patil", "Computer Science", "asha.patil@example.edu", [88, 79, 91, 84], "PPPPPPPPPP"),
    ("S102", "Rohan Deshmukh", "Computer Science", "rohan.d@example.edu", [72, 65, 70, 68], "PPPPPPPPAP"),
    ("S103", "Sneha Kulkarni", "Data Science", "sneha.k@example.edu", [95, 92, 89, 97], "PPPPPPPPPP"),
    ("S104", "Vikram Shinde", "Data Science", "vikram.s@example.edu", [45, 38, 52, 41], "PPAPAAPAPA"),
    ("S105", "Meera Joshi", "AI & ML", "meera.j@example.edu", [60, 58, 66, 62], "PPPPAPPPPP"),
    ("S106", "Karan Jadhav", "Data Science", "karan.j@example.edu", [78, 81, 75, 69], "PPPAPPPPAP"),
    ("S107", "Priya Nair", "AI & ML", "priya.n@example.edu", [55, 48, 60, 52], "PAPPAPPPPA"),
    ("S108", "Omkar More", "Computer Science", "omkar.m@example.edu", [30, 42, 35, 40], "PPAPPAPPAP"),
]
DAYS = ["2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06",
        "2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12", "2026-11-13"]


def build_sample_students():
    students = {}
    for roll, name, department, email, marks, pattern in STUDENTS:
        record = add_student(students, roll, name, department, email)
        set_marks(record, SUBJECTS, marks)
        for day, status in zip(DAYS, pattern):
            record_attendance(record, day, status)
    return students


def create_sample_files(data_dir):
    students = build_sample_students()
    save_data(students, data_dir)
    return students


if __name__ == "__main__":
    from config import DATA_DIR
    create_sample_files(DATA_DIR)
    print("Sample data written to", DATA_DIR)
