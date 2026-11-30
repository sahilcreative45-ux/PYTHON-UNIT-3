"""Permanent storage in CSV files: create, read, append and update.

students.csv    roll_number,name,department,email
marks.csv       roll_number,subject,marks
attendance.csv  roll_number,date,status
"""

import csv
import os
import shutil
from pathlib import Path

from attendance import record_attendance
from config import (ATTENDANCE_COLUMNS, ATTENDANCE_FILE, MARKS_COLUMNS, MARKS_FILE,
                    STUDENT_COLUMNS, STUDENTS_FILE)
from errors import DataFileError, StudentRecordError
from marks import set_mark
from records import add_student, list_students
from validation import validate_marks, validate_roll_number

FILES = {STUDENTS_FILE: STUDENT_COLUMNS, MARKS_FILE: MARKS_COLUMNS, ATTENDANCE_FILE: ATTENDANCE_COLUMNS}


def ensure_data_files(data_dir):
    """Create the data folder and any missing file (with its header row). Returns the names created."""
    data_dir = Path(data_dir)
    created = []
    try:
        data_dir.mkdir(parents=True, exist_ok=True)
        for name, columns in FILES.items():
            path = data_dir / name
            if not path.exists():
                with path.open("w", newline="", encoding="utf-8") as handle:
                    csv.writer(handle).writerow(columns)
                created.append(name)
    except OSError as error:
        raise DataFileError(f"Cannot create data files in {data_dir}: {error}") from error
    return created


def _backup(path):
    """Keep a copy of a damaged file as <name>.bad before it can be overwritten."""
    try:
        shutil.copy2(path, path.with_name(path.name + ".bad"))
    except OSError:
        pass


def _read_rows(path, columns, warnings):
    """Return [(line number, row dict)]. A file with the wrong header or unreadable bytes is backed up
    and treated as empty so the program can still start."""
    try:
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None or not set(columns) <= set(reader.fieldnames):
                warnings.append(f"{path.name} does not have the columns {', '.join(columns)}; "
                                f"it was ignored and copied to {path.name}.bad.")
                handle.close()
                _backup(path)
                return []
            return list(enumerate(reader, start=2))
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        warnings.append(f"{path.name} could not be read ({error}); it was ignored.")
        _backup(path)
        return []


def load_data(data_dir):
    """Read all files and return (students, warnings). Missing files are created empty; damaged
    rows are skipped and reported (the original file is kept as <name>.bad)."""
    data_dir = Path(data_dir)
    warnings = [f"{name} was missing - a new empty file was created." for name in ensure_data_files(data_dir)]
    students = {}
    skipped = {name: 0 for name in FILES}

    def skip(name, line, error):
        skipped[name] += 1
        warnings.append(f"{name} line {line}: {error} (row skipped)")

    for line, row in _read_rows(data_dir / STUDENTS_FILE, STUDENT_COLUMNS, warnings):
        try:
            add_student(students, row["roll_number"], row["name"], row["department"], row["email"] or "")
        except StudentRecordError as error:
            skip(STUDENTS_FILE, line, error)

    for line, row in _read_rows(data_dir / MARKS_FILE, MARKS_COLUMNS, warnings):
        try:
            roll = validate_roll_number(row["roll_number"])
            if roll not in students:
                raise StudentRecordError(f"marks for unknown student {roll}")
            set_mark(students[roll], row["subject"], validate_marks(row["marks"]))
        except StudentRecordError as error:
            skip(MARKS_FILE, line, error)

    for line, row in _read_rows(data_dir / ATTENDANCE_FILE, ATTENDANCE_COLUMNS, warnings):
        try:
            roll = validate_roll_number(row["roll_number"])
            if roll not in students:
                raise StudentRecordError(f"attendance for unknown student {roll}")
            record_attendance(students[roll], row["date"], row["status"])
        except StudentRecordError as error:
            skip(ATTENDANCE_FILE, line, error)

    for name, count in skipped.items():
        if count:
            _backup(data_dir / name)
            warnings.append(f"{count} row(s) skipped in {name}; the original file was copied to {name}.bad.")
    return students, warnings


def _write_csv_atomic(path, columns, rows):
    """Write to a temporary file, then rename, so a failure never leaves a half-written file."""
    temp = path.with_name(path.name + ".tmp")
    try:
        with temp.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(columns)
            writer.writerows(rows)
        os.replace(temp, path)
    except OSError as error:
        try:
            temp.unlink()
        except OSError:
            pass
        raise DataFileError(f"Cannot write {path.name}: {error}") from error


def save_data(students, data_dir):
    """Rewrite all three files from memory (this is how updates and deletions are stored)."""
    data_dir = Path(data_dir)
    try:
        data_dir.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        raise DataFileError(f"Cannot create {data_dir}: {error}") from error
    records = list_students(students)
    _write_csv_atomic(data_dir / STUDENTS_FILE, STUDENT_COLUMNS,
                      [[s["roll_number"], s["name"], s["department"], s["email"]] for s in records])
    _write_csv_atomic(data_dir / MARKS_FILE, MARKS_COLUMNS,
                      [[s["roll_number"], subject, f"{value:g}"]
                       for s in records for subject, value in sorted(s["marks"].items())])
    _write_csv_atomic(data_dir / ATTENDANCE_FILE, ATTENDANCE_COLUMNS,
                      [[s["roll_number"], day, status]
                       for s in records for day, status in sorted(s["attendance"].items())])


def append_student_record(student, data_dir):
    """Add one row to students.csv without rewriting the file (used when registering a student)."""
    data_dir = Path(data_dir)
    ensure_data_files(data_dir)
    try:
        with (data_dir / STUDENTS_FILE).open("a", newline="", encoding="utf-8") as handle:
            csv.writer(handle).writerow([student["roll_number"], student["name"],
                                         student["department"], student["email"]])
    except OSError as error:
        raise DataFileError(f"Cannot append to {STUDENTS_FILE}: {error}") from error
