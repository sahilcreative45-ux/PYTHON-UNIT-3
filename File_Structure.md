# File Structure and File Handling

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

## 1. Folders
| Folder | Content |
| --- | --- |
| `src/` | Source code (11 files) |
| `data/` | Student data files (permanent storage) |
| `reports/` | Report cards and the class report written by the program |
| `docs/` | Documentation |
| `screenshots/` | Screenshots of the program |
| `tests/` | Automated tests |
| `tools/` | Scripts that generate the test report, function library and screenshots |

`src/config.py` holds the folder and file names, so they can be changed in one place.

## 2. Data files
| File | Columns | Example rows |
| --- | --- | --- |
| `data/students.csv` | `roll_number,name,department,email` | `S101,Asha Patil,Computer Science,asha.patil@example.edu` |
| `data/marks.csv` | `roll_number,subject,marks` | `S101,Python,88` |
| `data/attendance.csv` | `roll_number,date,status` | `S101,2026-11-02,P` |
| `reports/S101_report_card.txt` | formatted text | the report card |
| `reports/class_report.txt` | formatted text | statistics and ranking |

One student has one row in `students.csv`, one row per subject in `marks.csv` and one row per day in `attendance.csv`; the roll number links the rows together.

## 3. File operations and where they happen
| Operation | Function | Used when |
| --- | --- | --- |
| **Create** | `ensure_data_files` | First run, or a file was deleted: creates the folder and the file with its header row |
| **Read** | `load_data` | Program start-up, and menu option 14 |
| **Append** | `append_student_record` | Registering a new student adds one line to `students.csv` without rewriting the file |
| **Update** | `save_data` | After marks, attendance, update or delete: all three files are rewritten from memory, so changed values replace the old ones and deleted students disappear |
| **Write report** | `save_report_card`, `save_class_report` | Menu options 11 and 12 |

## 4. Safe writing
`save_data` never writes straight into the real file. It writes `students.csv.tmp`, then renames it over `students.csv`. If the disk is full or the folder is read-only, the `.tmp` file is deleted and the old file is still complete.

## 5. Recovery from problems
| Situation | What the program does |
| --- | --- |
| Data folder or a file missing | Creates it (header only) and shows a warning |
| A file has the wrong columns, or cannot be read as text | Ignores that file, keeps a copy as `<name>.bad`, shows a warning |
| A row is invalid (bad roll number, marks above 100, bad date, unknown student, duplicate roll number) | Skips the row, shows the file name and line number, keeps a `.bad` copy of the whole file |
| Folder cannot be written | Shows a warning; the program keeps working in memory |

Because a later save rewrites the files without the skipped rows, the `.bad` copy is the way to get the original text back. Open it in a spreadsheet, fix the row, and put the corrected lines back.

## 6. Editing the files by hand
The CSV files can be opened in Excel or a text editor. Keep the header row, use `YYYY-MM-DD` dates and `P` or `A` for attendance, and keep each roll number in `students.csv` before it is used in the other files. The program checks everything when it loads.
