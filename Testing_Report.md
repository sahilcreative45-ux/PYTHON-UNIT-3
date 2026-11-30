# Testing Report

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

Generated on 30 November 2026 with Python 3.13.5. Regenerate with `python tools/generate_test_report.py`; run the tests alone with `python -m unittest discover -s tests -v`.

## Summary

| Category | Tests | Passed | Failed |
| --- | ---: | ---: | ---: |
| Unit testing | 13 | 13 | 0 |
| Module testing | 16 | 16 | 0 |
| File testing | 11 | 11 | 0 |
| Exception testing | 21 | 21 | 0 |
| Boundary testing | 7 | 7 | 0 |
| Integration testing | 11 | 11 | 0 |
| **Total** | **79** | **79** | **0** |

## Unit testing

One function at a time, with values worked out by hand.

| Test | What it checks | Result |
| --- | --- | --- |
| `UnitCalculationTests.test_attendance_percentage_by_hand` | 3 present out of 4 days = 75%. | Pass |
| `UnitCalculationTests.test_attendance_with_no_days` | No records gives 0% and the status 'No records'. | Pass |
| `UnitCalculationTests.test_average_by_hand` | (80 + 90) / 2 = 85. | Pass |
| `UnitCalculationTests.test_average_of_four_subjects` | (88 + 79 + 91 + 84) / 4 = 85.5. | Pass |
| `UnitCalculationTests.test_grades` | One typical average for each grade band. | Pass |
| `UnitCalculationTests.test_highest_and_lowest` | max() and min() pick the best and weakest subjects. | Pass |
| `UnitCalculationTests.test_pass_requires_every_subject` | One failed subject (35) makes the result Fail even with a high average. | Pass |
| `UnitValidationTests.test_date_and_status` | A past ISO date and 'p' are accepted and normalised. | Pass |
| `UnitValidationTests.test_department_and_subject_are_cleaned` | Spaces are collapsed in departments and subjects. | Pass |
| `UnitValidationTests.test_email_optional` | A blank email is allowed; a proper one is kept. | Pass |
| `UnitValidationTests.test_marks_accept_numbers_and_numeric_text` | 85, 85.5 and '72' are all valid marks. | Pass |
| `UnitValidationTests.test_name_is_cleaned` | Extra spaces are collapsed and each word is capitalised. | Pass |
| `UnitValidationTests.test_roll_number_is_trimmed_and_uppercased` | ' s101 ' becomes 'S101'. | Pass |

## Module testing

The functions of one module working together (records, marks, attendance, reports).

| Test | What it checks | Result |
| --- | --- | --- |
| `ModuleAttendanceTests.test_recording_and_summary` | Present, present, absent, present gives (3, 4, 75.0, 'Satisfactory'); one more absence makes it Low. | Pass |
| `ModuleAttendanceTests.test_same_date_is_corrected` | Recording the same date again replaces the earlier entry. | Pass |
| `ModuleMarksTests.test_class_statistics_by_hand` | Averages 90, 70, 50: class average 70, grades O/A/C, all pass. | Pass |
| `ModuleMarksTests.test_empty_class_statistics` | No students gives None instead of a division error. | Pass |
| `ModuleMarksTests.test_ranking_with_a_tie` | Averages 90, 80, 80, 70 are ranked 1, 2, 2, 4. | Pass |
| `ModuleMarksTests.test_set_marks_pairs_subjects_with_marks` | zip() pairs 'Python, DBMS' with '80, 90'. | Pass |
| `ModuleMarksTests.test_subject_names_ignore_case` | Entering 'python' after 'Python' corrects the same subject. | Pass |
| `ModuleRecordsTests.test_add_and_search` | A registered student is found; the roll number is stored in upper case. | Pass |
| `ModuleRecordsTests.test_delete_removes_the_record` | After deletion the student cannot be found. | Pass |
| `ModuleRecordsTests.test_duplicate_rejected` | The same roll number cannot be registered twice (case does not matter). | Pass |
| `ModuleRecordsTests.test_list_is_sorted` | Students are listed in roll-number order. | Pass |
| `ModuleRecordsTests.test_search_by_name_partial` | 'deshm' finds Rohan Deshmukh, case-insensitively. | Pass |
| `ModuleRecordsTests.test_update_changes_only_the_given_fields` | Updating the department keeps name and email. | Pass |
| `ModuleReportTests.test_class_report_contents` | Sample class: average 64.91, 6 passed and 2 failed, topper Sneha, low attendance S104 S107 S108. | Pass |
| `ModuleReportTests.test_report_card_contents` | Vikram's card shows total 176 of 400, average 44.00, grade D, Fail, attendance 50%. | Pass |
| `ModuleReportTests.test_report_without_marks` | A new student's report card says there are no marks instead of failing. | Pass |

## File testing

Creating, reading, appending and updating the CSV and report files.

| Test | What it checks | Result |
| --- | --- | --- |
| `FileStorageTests.test_append_adds_one_row_and_keeps_the_rest` | append_student_record adds a line without disturbing existing lines. | Pass |
| `FileStorageTests.test_append_creates_files_when_missing` | Appending when the data folder does not exist yet creates it. | Pass |
| `FileStorageTests.test_class_report_file` | The class report is written to reports/class_report.txt. | Pass |
| `FileStorageTests.test_deletion_removes_marks_and_attendance_rows` | After deleting S101 no file mentions it. | Pass |
| `FileStorageTests.test_ensure_creates_three_files_with_headers` | First run: the three files appear with their header rows; a second call creates nothing. | Pass |
| `FileStorageTests.test_file_contents_are_plain_csv` | Saved files can be read with the csv module: known rows are present. | Pass |
| `FileStorageTests.test_loading_tolerates_blank_email` | A student row with an empty email loads normally. | Pass |
| `FileStorageTests.test_no_temporary_files_left` | Atomic saving leaves no .tmp files behind. | Pass |
| `FileStorageTests.test_report_card_file` | A report card is written as reports/<roll>_report_card.txt and can be read back. | Pass |
| `FileStorageTests.test_save_and_load_round_trip` | The 8 sample students come back identical after save_data and load_data. | Pass |
| `FileStorageTests.test_updates_are_stored` | A changed name and a corrected mark are still there after reloading. | Pass |

## Exception testing

Bad input, missing records, missing or damaged files: the right error, and the program carries on.

| Test | What it checks | Result |
| --- | --- | --- |
| `ExceptionTests.test_all_errors_share_one_base_class` | The menu can catch StudentRecordError for every error the program raises on purpose. | Pass |
| `ExceptionTests.test_failed_update_changes_nothing` | A bad email stops the update; name and department stay as they were. | Pass |
| `ExceptionTests.test_future_date_rejected` | Attendance cannot be recorded for tomorrow. | Pass |
| `ExceptionTests.test_incorrect_roll_numbers` | Empty, short, long, spaced and symbol roll numbers raise InvalidRollNumberError. | Pass |
| `ExceptionTests.test_invalid_average_for_grade` | calculate_grade rejects averages outside 0-100 and non-numbers. | Pass |
| `ExceptionTests.test_invalid_marks` | Text, blank, None, True, NaN, infinity, negative and over-100 marks raise InvalidMarksError. | Pass |
| `ExceptionTests.test_invalid_other_values` | Bad names, subjects, dates and attendance status are rejected. | Pass |
| `ExceptionTests.test_mismatched_subjects_and_marks` | Two subjects with one mark are rejected and nothing is stored. | Pass |
| `ExceptionTests.test_missing_student_in_every_record_operation` | search, update and delete of an unknown roll number all raise StudentNotFoundError. | Pass |
| `ExceptionTests.test_missing_student_is_different_from_bad_roll_number` | 'S999' (well formed, not registered) -> StudentNotFoundError; 'S!' -> InvalidRollNumberError. | Pass |
| `ExceptionTests.test_no_marks` | Average, result and highest/lowest of a student without marks raise NoMarksError. | Pass |
| `ExceptionTests.test_one_bad_mark_stores_nothing` | If the second mark is invalid the first is not stored either. | Pass |
| `ExceptionFileTests.test_bad_attendance_rows_are_skipped` | A bad date and a bad status are skipped; the valid line loads. | Pass |
| `ExceptionFileTests.test_bad_marks_row_is_skipped_with_line_number` | Marks 150 on line 3 are skipped and reported; the valid row on line 2 still loads. | Pass |
| `ExceptionFileTests.test_binary_file_is_ignored` | A file that is not text is ignored with a warning instead of crashing. | Pass |
| `ExceptionFileTests.test_blocked_folder_raises_data_file_error` | When the data 'folder' is really a file, saving, appending and creating files raise DataFileError. | Pass |
| `ExceptionFileTests.test_duplicate_and_invalid_students_are_skipped` | A repeated roll number and a roll number with a symbol are skipped. | Pass |
| `ExceptionFileTests.test_missing_files_are_created` | No data folder at all: load_data creates the files, reports it, and returns no students. | Pass |
| `ExceptionFileTests.test_one_missing_file_only_recreates_that_file` | If only marks.csv is missing the students still load. | Pass |
| `ExceptionFileTests.test_rows_for_unknown_students_are_skipped` | Marks and attendance for a student who is not in students.csv are skipped. | Pass |
| `ExceptionFileTests.test_wrong_header_is_ignored_and_backed_up` | A students file with the wrong columns is ignored, copied to .bad, and the program can continue. | Pass |

## Boundary testing

Values exactly at, just inside and just outside every limit.

| Test | What it checks | Result |
| --- | --- | --- |
| `BoundaryTests.test_attendance_boundary` | Exactly 75% is Satisfactory; 3 of 5 days (60%) and 74 of 100 days (74%) are Low. | Pass |
| `BoundaryTests.test_grade_boundaries` | Each cut-off belongs to the higher grade: 90 O, 89.99 A+, 80 A+, 79.99 A, 70 A, 69.99 B, 60 B, 59.99 C, 50 C, 49.99 D, 40 D, 39.99 F. | Pass |
| `BoundaryTests.test_marks_boundaries` | 0 and 100 are valid; -0.01 and 100.01 are not. | Pass |
| `BoundaryTests.test_name_and_subject_length_boundaries` | A 50-character name and 30-character subject are valid; one more character is not. | Pass |
| `BoundaryTests.test_pass_mark_boundary` | A subject with exactly 40 passes; 39.99 fails. | Pass |
| `BoundaryTests.test_roll_number_length_boundaries` | 3 and 15 characters are valid; 2 and 16 are not. | Pass |
| `BoundaryTests.test_single_subject_and_single_student` | The smallest realistic data still works: one student, one subject. | Pass |

## Integration testing

Whole keyboard sessions through the real menu, including restarting the program.

| Test | What it checks | Result |
| --- | --- | --- |
| `IntegrationTests.test_damaged_rows_are_reported_and_backed_up` | A bad row in students.csv is skipped with a warning, the good row loads, and a .bad copy is kept. | Pass |
| `IntegrationTests.test_duplicate_registration_is_rejected` | Registering a roll number twice shows an error and keeps one record. | Pass |
| `IntegrationTests.test_errors_do_not_stop_the_program` | Bad roll number, missing student, bad marks and mismatched counts each give a message and the menu returns. | Pass |
| `IntegrationTests.test_full_workflow_and_persistence` | Register, enter marks, average, attendance, report, report card - then a second run still has it all. | Pass |
| `IntegrationTests.test_invalid_menu_choices_do_not_stop_the_program` | Letters, an unknown number, a blank line and a negative number are rejected; Exit still works. | Pass |
| `IntegrationTests.test_missing_files_at_start` | Starting with no data folder creates the files, warns, and the program works. | Pass |
| `IntegrationTests.test_reload_discards_unsaved_memory_changes_only` | Option 14 reloads what is on disk (here: the 8 sample students). | Pass |
| `IntegrationTests.test_sample_data_class_report_and_saved_file` | Loading the sample data and saving the class report writes class_report.txt. | Pass |
| `IntegrationTests.test_search_by_name_and_list` | Searching by part of a name finds the student; the list shows the total. | Pass |
| `IntegrationTests.test_unwritable_data_folder_keeps_the_program_alive` | If the data folder cannot be created the program warns and still lets the user exit. | Pass |
| `IntegrationTests.test_update_and_delete_are_saved` | An update and a confirmed delete both survive a restart; an invalid update changes nothing. | Pass |

## Debugging log

Problems found while building this version, how they were found, and how they were fixed.

| # | Problem | How it was found | Fix |
| --- | --- | --- | --- |
| 1 | The class report listed grades alphabetically (`A: 1, A+: 1, B: 2 ... O: 1`), which looks wrong. | Reading the output of a trial run of `generate_class_report` | `class_statistics` now builds the grade dictionary in grade order (O, A+, A, B, C, D, F) using `GRADE_ORDER`. |
| 2 | Two new tests failed with `InvalidRollNumberError` for the roll number `S1`. | The traceback printed by `unittest` pointed at `validate_roll_number` | The program was right: roll numbers must have at least 3 characters (the boundary tests check this). The test data was changed to `S01`, `S02` ... |

**Debugging techniques used**
- Run a failing test alone: `python -m unittest tests.test_files.FileStorageTests.test_append_adds_one_row_and_keeps_the_rest` (from the `tests` folder: `python -m unittest test_files.FileStorageTests.test_...`).
- Read the traceback from the bottom up: the last line names the error, the lines above show which function called which.
- Print intermediate values (for example the `warnings` list returned by `load_data`) to see what the program actually read.
- Open the data files in a text editor or spreadsheet to compare what is stored with what the screen shows.
- Step through code with `python -m pdb src/main.py` (commands: `n` next line, `s` step into, `p variable`, `c` continue).
- Keep a failing input as a permanent test so the bug cannot return.

## Manual user testing checklist

Ask a classmate (or do it yourself) to run `python src/main.py`, tick each item and write down anything confusing.

| # | Task for the tester | Expected result | Result / comments |
| --- | --- | --- | --- |
| 1 | Choose 15 to load the sample data | "Sample data loaded and saved: 8 students." | |
| 2 | Register a new student (option 1) | The student appears in option 6 | |
| 3 | Register the same roll number again | Error message, no duplicate | |
| 4 | Enter marks `150` or `abc` (option 7) | Error message, nothing stored | |
| 5 | Search roll number `S!` and `S999` | Two different messages | |
| 6 | Enter a menu choice such as `abc` or `99` | "Invalid choice" and the menu returns | |
| 7 | Show a report card (option 10) and save it (option 11) | A file appears in the `reports` folder | |
| 8 | Close the program and start it again | Students, marks and attendance are still there | |
| 9 | Delete the file `data/marks.csv` and start the program | Warning that it was recreated; program works | |
| 10 | Delete a student and answer `n` | The student is kept | |

