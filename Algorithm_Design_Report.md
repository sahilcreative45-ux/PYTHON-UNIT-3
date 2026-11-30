# Algorithm Design Report

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

Each algorithm was written before the code. Function names refer to `src/`.
`n` means the number of students (or subjects, where stated).

## A1. Student registration - `add_student`
**Input:** roll number, name, department, email. **Output:** new record.
1. Check the roll number format (3-15 letters/digits); make it upper case.
2. If the roll number is already in the dictionary, stop with "already exists".
3. Check the name, department and email.
4. Build the record with empty marks and attendance.
5. Store it in the dictionary under its roll number; append one row to `students.csv`.
Cost: one dictionary lookup, O(1).

## A2. Record searching - `search_student`, `search_by_name`
**By roll number:** check the format (a bad format is a different error from "not found"); look the roll number up; return it or report "not found". O(1).
**By name:** make the text lower case; go through the students in roll-number order and keep those whose lower-case name contains the text. O(n).

## A3. Update - `update_student`
1. Find the student (algorithm A2).
2. For each of name, department and email: if a new value was given, check it; otherwise keep the old value.
3. Only when all checks pass, replace the three fields.
4. Rewrite the data files.

## A4. Delete - `delete_student`
1. Find the student (A2). 2. Ask the user to confirm. 3. Remove the record from the dictionary (this also removes its marks and attendance). 4. Rewrite the data files.

## A5. Marks entry - `set_marks`
1. Split the subject text and the marks text at commas.
2. If the counts differ or are zero, stop.
3. Pair each subject with its mark using `zip()`; check every pair (subject name, marks 0-100).
4. Only if all pairs are valid, store them. A subject already present under another capitalisation is corrected, not duplicated.

## A6. Average calculation - `calculate_average`
1. If there are no marks, report "no marks recorded".
2. `average = sum(marks) / len(marks)`.

## A7. Grade generation - `calculate_grade`
1. Check the average is a number from 0 to 100.
2. Go through the bands from highest to lowest: O 90, A+ 80, A 70, B 60, C 50, D 40.
3. Return the first grade whose minimum is not above the average; if none, return F.
**Result:** the student passes only when `min(marks) >= 40`.

## A8. Attendance calculation - `attendance_percentage`
1. If no days are recorded, the percentage is 0 and the status is "No records".
2. `present = number of days marked P`; `percentage = present / number of days x 100`.
3. Status is "Low" below 75, otherwise "Satisfactory".

## A9. Ranking and class statistics - `rank_students`, `class_statistics`
1. Compute every student's average (students without marks are left out).
2. Sort by average, highest first (roll number breaks ties).
3. Walk through the sorted list with `enumerate`: a student with the same average as the previous one gets the same rank, otherwise the rank equals the position.
4. Class average = `sum(averages) / len(averages)`; highest and lowest are the first and last in the list; count each grade; count passes.
Cost: dominated by the sort, O(n log n).

## A10. Student report generation - `generate_report`
1. Print the personal details. 2. Number the subjects with `enumerate` and show their marks in alphabetical order. 3. Show total (`sum`), average, highest (`max`), lowest (`min`), grade, result. 4. Show attendance days present, days recorded, percentage and status. 5. For "save report card", write the same text to `reports/<roll>_report_card.txt`.

## A11. Save - `save_data`, `append_student_record`
**Append (new student):** make sure the files exist; open `students.csv` for appending; write one row.
**Rewrite (everything else):** for each of the three files write the header and all rows to `<file>.tmp`, then rename the temporary file over the real one. If anything fails, delete the temporary file and report the error; the old file is untouched.

## A12. Load - `load_data`
1. Create any missing file with its header row and note it.
2. Read `students.csv`: for each row (line numbers counted with `enumerate`) validate and add the student; on error skip the row and note the line.
3. Read `marks.csv` and `attendance.csv` the same way; rows for unknown students are skipped.
4. If a file has the wrong columns or cannot be read, ignore it and keep a copy as `<file>.bad`. If any row was skipped, also keep a `.bad` copy.
5. Return the students and the list of notes (warnings).
Cost: one pass over each file, O(total rows).
