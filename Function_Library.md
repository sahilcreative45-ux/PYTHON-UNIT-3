# Function Library

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

Generated from the source code by `python tools/generate_function_docs.py`: signatures and descriptions come from the functions' own docstrings. "Raises" lists errors raised directly in the function body (errors raised by functions it calls are not repeated).

## `src/validation.py`

Input validation. Each function returns a cleaned value or raises an error

| Function | What it does | Raises |
| --- | --- | --- |
| `validate_roll_number(value)` | Return the roll number in upper case, e.g. ' s101 ' -> 'S101'. | InvalidRollNumberError |
| `validate_name(value)` |  | InvalidInputError |
| `validate_department(value)` |  | InvalidInputError |
| `validate_email(value)` | Email is optional: blank is accepted, anything else must look like name@domain.tld. | InvalidInputError |
| `validate_subject(value)` |  | InvalidInputError |
| `validate_marks(value)` | Return marks as a float between MIN_MARKS and MAX_MARKS (inclusive). | InvalidMarksError |
| `validate_date(value)` | Return an ISO date string (YYYY-MM-DD). Future dates are not allowed. | InvalidInputError |
| `validate_status(value)` |  | InvalidInputError |

## `src/records.py`

Record operations. `students` is a dictionary {roll_number: student_record}; a student record is

| Function | What it does | Raises |
| --- | --- | --- |
| `add_student(students, roll_number, name, department, email='')` | Register a new student and return the record. Nothing changes if any value is invalid. | DuplicateStudentError |
| `search_student(students, roll_number)` | Return the record for a roll number. A badly formed roll number and a roll number | StudentNotFoundError |
| `search_by_name(students, text)` |  | InvalidInputError |
| `update_student(students, roll_number, name=None, department=None, email=None)` | Change name, department and/or email (None keeps the current value). | - |
| `delete_student(students, roll_number)` | Remove a student (with their marks and attendance) and return the removed record. | - |
| `list_students(students)` | All students ordered by roll number. | - |

## `src/marks.py`

Marks, averages, grades and class statistics (uses sum, max, min, len, sorted, zip, enumerate).

| Function | What it does | Raises |
| --- | --- | --- |
| `set_mark(student, subject, marks)` | Store (or correct) the marks for one subject. | - |
| `set_marks(student, subjects, marks_list)` | Store several subjects at once. Subjects and marks are paired with zip(); | InvalidInputError |
| `calculate_average(student)` | Average of the recorded subject marks: sum(marks) / len(marks). | NoMarksError |
| `calculate_grade(average)` | Grade for an average: O>=90, A+>=80, A>=70, B>=60, C>=50, D>=40, otherwise F. | InvalidMarksError |
| `has_passed(student)` | True when every subject is at least PASS_MARK. | NoMarksError |
| `highest_and_lowest(student)` | ((best subject, marks), (weakest subject, marks)). | NoMarksError |
| `students_with_marks(students)` |  | - |
| `rank_students(students)` | [(rank, student, average)] from highest average to lowest; equal averages share a rank. | - |
| `class_statistics(students)` | Headline numbers for the whole class. | - |

## `src/attendance.py`

Attendance recording and calculation.

| Function | What it does | Raises |
| --- | --- | --- |
| `record_attendance(student, day, status)` | Record P (present) or A (absent) for a date; recording the same date again corrects it. | - |
| `attendance_percentage(student)` | Percentage of recorded days on which the student was present (0.0 when no days recorded). | - |
| `attendance_status(student)` |  | - |
| `attendance_summary(student)` | (days present, days recorded, percentage, status). | - |

## `src/reports.py`

Report generation: on screen and as report-card files.

| Function | What it does | Raises |
| --- | --- | --- |
| `generate_report(student)` | Return the report card for one student as text. | - |
| `generate_class_report(students)` | Return the class report (statistics and ranking) as text. | - |
| `save_report_card(student, reports_dir)` | Write reports/<roll>_report_card.txt and return its path. | - |
| `save_class_report(students, reports_dir)` |  | - |

## `src/storage.py`

Permanent storage in CSV files: create, read, append and update.

| Function | What it does | Raises |
| --- | --- | --- |
| `ensure_data_files(data_dir)` | Create the data folder and any missing file (with its header row). Returns the names created. | DataFileError |
| `load_data(data_dir)` | Read all files and return (students, warnings). Missing files are created empty; damaged | StudentRecordError |
| `save_data(students, data_dir)` | Rewrite all three files from memory (this is how updates and deletions are stored). | DataFileError |
| `append_student_record(student, data_dir)` | Add one row to students.csv without rewriting the file (used when registering a student). | DataFileError |

## `src/sample_data.py`

Sample data: 8 students, 4 subjects, 10 days of attendance (fixed values, so results never change).

| Function | What it does | Raises |
| --- | --- | --- |
| `build_sample_students()` |  | - |
| `create_sample_files(data_dir)` |  | - |

## `src/menu.py`

The text menu. Every action catches StudentRecordError, so a mistake never ends the program.

| Function | What it does | Raises |
| --- | --- | --- |
| `ask(prompt)` |  | - |
| `split_list(text)` |  | - |
| `persist(ctx)` | Save everything; a file problem is reported but does not stop the program. | - |
| `menu_text()` |  | - |
| `run(data_dir=DATA_DIR, reports_dir=REPORTS_DIR)` | Load the saved records, then repeat the menu until the user exits. | - |

The `action_*` functions are the menu handlers; each one reads the user's input, calls the functions above and prints the result. Errors from `errors.py` are caught in `run()`.

## `src/errors.py`

Custom exceptions. All of them inherit from StudentRecordError, so the menu can

| Exception | Meaning |
| --- | --- |
| `StudentRecordError` (Exception) | Base class for every error raised on purpose by this program. |
| `InvalidRollNumberError` (StudentRecordError) | The roll number is empty or has the wrong format. |
| `InvalidMarksError` (StudentRecordError) | Marks are not a number between 0 and 100. |
| `InvalidInputError` (StudentRecordError) | Any other bad value (name, email, date, subject, menu input ...). |
| `StudentNotFoundError` (StudentRecordError) | No student has this roll number. |
| `DuplicateStudentError` (StudentRecordError) | A student with this roll number already exists. |
| `NoMarksError` (StudentRecordError) | The student has no marks recorded yet. |
| `DataFileError` (StudentRecordError) | A data or report file could not be written. |

## `src/config.py`

Settings shared by all modules: folders, file names and grading rules.

