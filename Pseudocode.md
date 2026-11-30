# Pseudocode Document

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

Pseudocode was written for every operation before the Python code.

## add_student(students, roll, name, department, email)
```
roll <- VALIDATE_ROLL(roll)                  // raises InvalidRollNumberError
IF roll IN students THEN RAISE DuplicateStudentError
record <- NEW student with
            name       <- VALIDATE_NAME(name)
            department <- VALIDATE_DEPARTMENT(department)
            email      <- VALIDATE_EMAIL(email)
            marks      <- empty dictionary
            attendance <- empty dictionary
students[roll] <- record
RETURN record
```

## search_student(students, roll)
```
roll <- VALIDATE_ROLL(roll)                  // bad format -> InvalidRollNumberError
IF roll NOT IN students THEN RAISE StudentNotFoundError
RETURN students[roll]
```

## search_by_name(students, text)
```
needle <- lower case of text, spaces collapsed
IF needle is empty THEN RAISE InvalidInputError
found <- empty list
FOR EACH student IN students sorted by roll number
    IF needle IS INSIDE lower case of student.name THEN ADD student TO found
RETURN found
```

## update_student(students, roll, name, department, email)
```
record <- search_student(students, roll)
new_name       <- IF name       is None THEN record.name       ELSE VALIDATE_NAME(name)
new_department <- IF department is None THEN record.department ELSE VALIDATE_DEPARTMENT(department)
new_email      <- IF email      is None THEN record.email      ELSE VALIDATE_EMAIL(email)
record.name, record.department, record.email <- new_name, new_department, new_email
RETURN record
```

## delete_student(students, roll)
```
record <- search_student(students, roll)
REMOVE record.roll FROM students
RETURN record
```

## set_marks(student, subjects, marks_list)
```
IF LENGTH(subjects) <> LENGTH(marks_list) THEN RAISE InvalidInputError
IF subjects is empty THEN RAISE InvalidInputError
checked <- empty list
FOR EACH (subject, mark) IN ZIP(subjects, marks_list)
    ADD (VALIDATE_SUBJECT(subject), VALIDATE_MARKS(mark)) TO checked     // any error stops here
FOR EACH (subject, mark) IN checked
    student.marks[existing spelling of subject OR subject] <- mark
```

## validate_marks(value)
```
IF value is True or False THEN RAISE InvalidMarksError
TRY number <- convert value to a decimal number
    ON failure RAISE InvalidMarksError
IF number is not finite THEN RAISE InvalidMarksError
IF number < 0 OR number > 100 THEN RAISE InvalidMarksError
RETURN number
```

## calculate_average(student)
```
IF student.marks is empty THEN RAISE NoMarksError
RETURN SUM(student.marks values) / LENGTH(student.marks)
```

## calculate_grade(average)
```
IF average is not a number from 0 to 100 THEN RAISE InvalidMarksError
FOR EACH (minimum, grade) IN [(90,O), (80,A+), (70,A), (60,B), (50,C), (40,D)]
    IF average >= minimum THEN RETURN grade
RETURN F
```

## has_passed(student)
```
IF student.marks is empty THEN RAISE NoMarksError
RETURN MINIMUM(student.marks values) >= 40
```

## record_attendance(student, date, status)
```
date   <- VALIDATE_DATE(date)       // YYYY-MM-DD, not in the future
status <- VALIDATE_STATUS(status)   // P or A
student.attendance[date] <- status  // same date again corrects the entry
```

## attendance_percentage(student)
```
IF student.attendance is empty THEN RETURN 0
present <- number of values equal to "P"
RETURN present / LENGTH(student.attendance) * 100
```

## rank_students(students)
```
scored <- SORTED list of (average, student) for students with marks, highest average first (roll number breaks ties)
previous_average <- none ; previous_rank <- 0 ; ranking <- empty list
FOR EACH (position, (average, student)) IN ENUMERATE(scored, starting at 1)
    IF average = previous_average THEN rank <- previous_rank ELSE rank <- position
    ADD (rank, student, average) TO ranking
    previous_average <- average ; previous_rank <- rank
RETURN ranking
```

## class_statistics(students)
```
ranking <- rank_students(students)
averages <- all averages in ranking
class_average <- IF averages is empty THEN none ELSE SUM(averages) / LENGTH(averages)
highest <- first entry of ranking ; lowest <- last entry of ranking
count students per grade in grade order ; passed <- number of students for whom has_passed is true
RETURN the numbers
```

## generate_report(student)
```
lines <- title, roll number, name, department, email
IF student has marks THEN
    FOR EACH (number, (subject, marks)) IN ENUMERATE(SORTED subjects, starting at 1)
        ADD "number subject marks" TO lines
    total <- SUM(marks) ; average <- calculate_average(student)
    best <- MAXIMUM subject by marks ; worst <- MINIMUM subject by marks
    ADD total, average, best, worst, grade, Pass or Fail TO lines
ELSE ADD "No marks recorded." TO lines
ADD attendance days present, days recorded, percentage and status TO lines
RETURN lines joined with line breaks
```

## save_report_card(student, reports_folder)
```
text <- generate_report(student)
CREATE reports_folder if needed
WRITE text TO reports_folder / (roll + "_report_card.txt")
ON file error RAISE DataFileError
RETURN file path
```

## append_student_record(student, data_folder)
```
ENSURE the three data files exist (create with headers if missing)
OPEN students.csv for appending
WRITE one row: roll, name, department, email
ON file error RAISE DataFileError
```

## save_data(students, data_folder)
```
CREATE data_folder if needed                 // error -> DataFileError
FOR EACH file IN (students.csv, marks.csv, attendance.csv)
    rows <- rows built from all students sorted by roll number
    WRITE header and rows TO file + ".tmp"
    IF writing failed THEN DELETE the .tmp file ; RAISE DataFileError
    RENAME file + ".tmp" TO file
```

## load_data(data_folder)
```
warnings <- empty ; students <- empty
FOR EACH file that does not exist: CREATE it with its header ; ADD "file was missing" TO warnings
FOR EACH (line, row) IN ENUMERATE rows of students.csv (starting at line 2)
    TRY add_student(students, row values)
    ON StudentRecordError: SKIP the row ; ADD "file line N: error" TO warnings
FOR EACH row of marks.csv
    TRY IF roll NOT IN students THEN error ELSE set the mark
    ON error: skip and warn
FOR EACH row of attendance.csv
    TRY IF roll NOT IN students THEN error ELSE record the attendance
    ON error: skip and warn
FOR EACH file with a wrong header, unreadable bytes or skipped rows: COPY it to file + ".bad"
RETURN students, warnings
```

## Menu loop - run(data_folder, reports_folder)
```
TRY students, warnings <- load_data(data_folder)
    SHOW each warning
ON StudentRecordError: SHOW warning ; students <- empty
LOOP
    SHOW menu ; choice <- READ input
    IF choice = "0" THEN SHOW goodbye ; STOP
    IF choice NOT IN menu THEN SHOW "invalid choice" ; CONTINUE
    TRY run the action for choice
    ON StudentRecordError: SHOW "Error: " + message
    ON any other error:    SHOW "Unexpected problem" + message     // last resort, program keeps running
```
