# Student Record and Academic Management System - Version 3
## Modular Programming and Persistent Data Management

**Student:** Sahil Bhakare
**PRN:** 2126UDSM1037
**Project:** The Student Record Management System rebuilt as a modular program (reusable functions in separate modules) with permanent file storage and graceful error handling.

## What is new in Version 3
| Area | Version 3 |
| --- | --- |
| Modular design | 11 files in `src/` (each module has one job) with 43 small reusable functions |
| Permanent storage | Students, marks and attendance in CSV files in `data/`; report cards in `reports/` |
| File operations | create (first run), read (start-up), append (new student), update (rewrite after changes) |
| Exception handling | Invalid marks, missing students, incorrect roll numbers, missing or damaged files and invalid menu choices never stop the program |
| Built-in functions | `sum`, `max`, `min`, `len`, `sorted`, `zip`, `enumerate` (see `docs/Built_in_Functions.md`) |
| Testing | 79 automated tests: unit, module, file, exception, boundary and integration |
| Documentation | Design document, algorithms, flowcharts, pseudocode, function library, file structure, test report, screenshots |

## Requirements
Python 3.9 or later. No third-party packages are needed to run the program or the tests. (`tools/make_screenshots.py` uses Matplotlib, only to draw the screenshots.)

## Run
From this folder:
```bash
python src/main.py
```
Choose **15** to load sample data (8 students), or choose **1** to register your own. Records are saved automatically and are still there the next time you start the program.

Run the tests:
```bash
python -m unittest discover -s tests -v
```

Regenerate the generated documents:
```bash
python tools/generate_test_report.py      # docs/Testing_Report.md
python tools/generate_function_docs.py    # docs/Function_Library.md
python tools/make_screenshots.py          # screenshots/*.png
```

## Project structure
```
student_record_system_v3/
|-- README.md
|-- src/                 Source code
|   |-- main.py          Starts the program
|   |-- menu.py          Menu and user interaction
|   |-- records.py       add / search / update / delete / list students
|   |-- marks.py         marks, average, grade, ranking, class statistics
|   |-- attendance.py    attendance recording and percentage
|   |-- reports.py       report card and class report (screen and file)
|   |-- storage.py       save_data, load_data, append, file recovery
|   |-- validation.py    input checks
|   |-- errors.py        custom exceptions
|   |-- config.py        folders, file names, grading rules
|   `-- sample_data.py   8 sample students
|-- data/                Student data (students.csv, marks.csv, attendance.csv)
|-- reports/             Saved report cards and class report
|-- docs/                Documentation
|-- screenshots/         Screenshots of the program
|-- tests/               Automated tests
`-- tools/               Scripts that generate the test report, function library and screenshots
```

## Main menu
```
 1. Add student                  9. Record attendance
 2. Search by roll number       10. Show student report card
 3. Search by name              11. Save report card to a file
 4. Update student              12. Class report and ranking
 5. Delete student              13. Save data now
 6. List all students           14. Reload data from files
 7. Enter marks                 15. Load sample data
 8. Calculate average and grade  0. Exit
```

## Rules
| Item | Rule |
| --- | --- |
| Roll number | 3-15 letters or digits; stored in upper case |
| Marks | Number from 0 to 100 |
| Grade | O 90+, A+ 80+, A 70+, B 60+, C 50+, D 40+, otherwise F (on the average) |
| Pass | At least 40 in every subject |
| Attendance | Days present / days recorded; below 75% is "Low" |
| Dates | `YYYY-MM-DD`, not in the future |

## Documentation
| Deliverable | File |
| --- | --- |
| Functional Design Document | `docs/Functional_Design_Document.md` |
| Algorithm Design Report | `docs/Algorithm_Design_Report.md` |
| Flowchart Collection | `docs/Flowcharts.md` |
| Pseudocode Document | `docs/Pseudocode.md` |
| Function Library (documentation) | `docs/Function_Library.md` and the code in `src/` |
| File Handling Implementation | `src/storage.py`, `docs/File_Structure.md` |
| Exception Handling Report | `docs/Exception_Handling_Report.md` |
| Built-in functions | `docs/Built_in_Functions.md` |
| Testing Report | `docs/Testing_Report.md` |
| Screenshots | `screenshots/` |

## GitHub link
Replace this placeholder after uploading the project:
https://github.com/sahilcreative45-ux/PYTHON-UNIT-3.git
