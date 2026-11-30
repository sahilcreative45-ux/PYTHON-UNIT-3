# Functional Design Document

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037
**Project:** Student Record and Academic Management System - Version 3

## 1. Purpose
Version 3 turns the Student Record Management System into a modular program that keeps its data permanently and keeps running when the user or the files cause errors. The work follows the workflow:
Problem understanding > Algorithm design > Flowchart > Pseudocode > Modular design > Python implementation > Testing > Documentation.

## 2. Problem understanding
The earlier versions kept records only in memory and put most logic in one file. Problems:
| Problem | Effect |
| --- | --- |
| Records disappear when the program closes | Work must be repeated |
| Logic for many tasks is mixed together | Hard to read, test and reuse |
| Bad input can crash the program | Users lose their session |
| No files for marks, attendance or report cards | Nothing can be shared or printed |

## 3. Independent modules identified
| Module (activity 1) | Function(s) | Input | Output |
| --- | --- | --- | --- |
| Add student | `add_student` | roll number, name, department, email | new record |
| Search student | `search_student`, `search_by_name` | roll number / name text | record(s) |
| Update student | `update_student` | roll number, new values | changed record |
| Delete student | `delete_student` | roll number | removed record |
| Calculate average marks | `calculate_average` | student record | average |
| Generate grade | `calculate_grade` | average | grade |
| Generate reports | `generate_report`, `generate_class_report`, `save_report_card` | record(s) | text / file |
| Save records | `save_data`, `append_student_record` | students | CSV files |
| Load records | `load_data` | data folder | students + warnings |
| (supporting) Attendance | `record_attendance`, `attendance_percentage` | date, P/A | percentage |
| (supporting) Validation | `validate_*` | raw text | clean value or error |

## 4. Functional requirements
1. Register, search (by roll number and by name), update and delete students.
2. Enter marks for any subjects; correct marks later.
3. Calculate each student's total, average, highest and lowest subject, grade and pass/fail result.
4. Record daily attendance and calculate the attendance percentage.
5. Show and save a report card for a student and a class report with ranking.
6. Save everything to files automatically and load it at start-up.
7. Report every error with a clear message and continue running.

## 5. Non-functional requirements
- Clean, reusable, documented functions (docstrings on every public function).
- One module = one responsibility; modules do not depend on the menu.
- A failed operation must not leave data half-changed (values are validated before anything is stored).
- A failed save must not damage an existing good file (write to a temporary file, then rename).
- Damaged files must not be silently lost (a copy is kept as `<file>.bad`).

## 6. Data design
In memory, one dictionary: `{roll_number: student_record}`.
```
student_record = {
    "roll_number": "S101",
    "name": "Asha Patil",
    "department": "Computer Science",
    "email": "asha.patil@example.edu",
    "marks": {"Python": 88.0, "DBMS": 91.0},          # subject -> marks
    "attendance": {"2026-11-02": "P", "2026-11-03": "A"}   # date -> P or A
}
```
On disk: three CSV files (see `File_Structure.md`).

## 7. Module structure
```
menu.py  --->  records.py, marks.py, attendance.py, reports.py, storage.py, sample_data.py
records.py, marks.py, attendance.py, storage.py  --->  validation.py
all modules  --->  errors.py, config.py
```
`menu.py` is the only module that reads from the keyboard or prints prompts. The others take and return values, so they can be tested without typing.

## 8. User interface
A numbered text menu (0-15). Each action asks for what it needs, shows the result or an `Error:` line, and returns to the menu. Invalid menu choices are rejected with a message.

## 9. Processing rules
See `README.md` (roll number, marks, grade, pass, attendance and date rules) and `Algorithm_Design_Report.md`.

## 10. Error handling summary
Custom exceptions (`errors.py`) for invalid marks, incorrect roll numbers, missing students, duplicates, missing marks and file write failures; menu choices checked in `run()`; missing, damaged or unreadable files recovered in `load_data()`. Details in `Exception_Handling_Report.md`.

## 11. Assumptions and limits
One set of records per run; one user at a time; subjects are free text; attendance is per day, not per subject; no login.

## 12. Design decisions
| Decision | Reason |
| --- | --- |
| Dictionary keyed by roll number | Search is one lookup and duplicates are impossible |
| CSV files | Open in Excel or any editor; simple to read and write with Python's `csv` module |
| Append for new students, rewrite for changes | Shows both file operations; an update must replace stored text, so the file is rewritten |
| Validate first, change second | Failed operations change nothing |
| Skip bad rows instead of refusing to start | The user can still use the good data and the bad rows are reported |

## 13. Traceability: assignment activities to this project
| Activity / deliverable | Where |
| --- | --- |
| 1 Problem understanding | sections 2-4 above |
| 2 Algorithm design | `Algorithm_Design_Report.md` |
| 3 Flowcharts | `Flowcharts.md` (all seven required plus the menu loop and marks calculation) |
| 4 Pseudocode | `Pseudocode.md` |
| 5 Function development | `src/records.py`, `marks.py`, `attendance.py`, `reports.py`, `storage.py` |
| 6 Built-in functions | `Built_in_Functions.md` |
| 7 File handling | `src/storage.py`, `src/reports.py`, `File_Structure.md` |
| 8 File organisation | folders `src/`, `data/`, `reports/`, `docs/`, `screenshots/`, `tests/` |
| 9 Exception handling | `src/errors.py`, `Exception_Handling_Report.md` |
| 10 System integration | `src/menu.py`, `tests/test_integration.py` |
| 11 Testing | `tests/`, `Testing_Report.md` |
| 12 Documentation | `docs/`, `README.md`, `screenshots/` |
