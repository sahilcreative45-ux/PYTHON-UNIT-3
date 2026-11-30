"""Marks, averages, grades and class statistics (uses sum, max, min, len, sorted, zip, enumerate)."""

from config import GRADE_BANDS, LOWEST_GRADE, PASS_MARK
from errors import InvalidInputError, InvalidMarksError, NoMarksError
from records import list_students
from validation import validate_marks, validate_subject


def _existing_key(marks, subject):
    """Find a subject already stored under any capitalisation (Python == python)."""
    for key in marks:
        if key.casefold() == subject.casefold():
            return key
    return subject


GRADE_ORDER = [grade for _, grade in GRADE_BANDS] + [LOWEST_GRADE]


def set_mark(student, subject, marks):
    """Store (or correct) the marks for one subject."""
    subject = validate_subject(subject)
    student["marks"][_existing_key(student["marks"], subject)] = validate_marks(marks)


def set_marks(student, subjects, marks_list):
    """Store several subjects at once. Subjects and marks are paired with zip();
    if any value is invalid nothing is stored."""
    if len(subjects) != len(marks_list):
        raise InvalidInputError(
            f"Got {len(subjects)} subject(s) but {len(marks_list)} mark(s). Enter one mark per subject.")
    if not subjects:
        raise InvalidInputError("Enter at least one subject and mark.")
    checked = [(validate_subject(s), validate_marks(m)) for s, m in zip(subjects, marks_list)]
    for subject, marks in checked:
        student["marks"][_existing_key(student["marks"], subject)] = marks


def calculate_average(student):
    """Average of the recorded subject marks: sum(marks) / len(marks)."""
    marks = student["marks"]
    if not marks:
        raise NoMarksError(f"No marks recorded for {student['roll_number']}.")
    return sum(marks.values()) / len(marks)


def calculate_grade(average):
    """Grade for an average: O>=90, A+>=80, A>=70, B>=60, C>=50, D>=40, otherwise F."""
    if isinstance(average, bool) or not isinstance(average, (int, float)) or not 0 <= average <= 100:
        raise InvalidMarksError("Average must be a number between 0 and 100.")
    for minimum, grade in GRADE_BANDS:
        if average >= minimum:
            return grade
    return LOWEST_GRADE


def has_passed(student):
    """True when every subject is at least PASS_MARK."""
    if not student["marks"]:
        raise NoMarksError(f"No marks recorded for {student['roll_number']}.")
    return min(student["marks"].values()) >= PASS_MARK


def highest_and_lowest(student):
    """((best subject, marks), (weakest subject, marks))."""
    if not student["marks"]:
        raise NoMarksError(f"No marks recorded for {student['roll_number']}.")
    items = student["marks"].items()
    return max(items, key=lambda kv: kv[1]), min(items, key=lambda kv: kv[1])


def students_with_marks(students):
    return [s for s in list_students(students) if s["marks"]]


def rank_students(students):
    """[(rank, student, average)] from highest average to lowest; equal averages share a rank."""
    scored = sorted(((calculate_average(s), s) for s in students_with_marks(students)),
                    key=lambda pair: (-pair[0], pair[1]["roll_number"]))
    ranking, previous_average, previous_rank = [], None, 0
    for position, (average, student) in enumerate(scored, start=1):
        rank = previous_rank if average == previous_average else position
        ranking.append((rank, student, average))
        previous_average, previous_rank = average, rank
    return ranking


def class_statistics(students):
    """Headline numbers for the whole class."""
    ranking = rank_students(students)
    averages = [average for _, _, average in ranking]
    grades = {}
    for _, _, average in ranking:
        grade = calculate_grade(average)
        grades[grade] = grades.get(grade, 0) + 1
    passed = sum(1 for _, student, _ in ranking if has_passed(student))
    return {
        "students": len(students),
        "with_marks": len(ranking),
        "class_average": sum(averages) / len(averages) if averages else None,
        "highest": (ranking[0][1]["name"], ranking[0][2]) if ranking else None,
        "lowest": (ranking[-1][1]["name"], ranking[-1][2]) if ranking else None,
        "grades": {g: grades[g] for g in GRADE_ORDER if g in grades},
        "passed": passed,
        "failed": len(ranking) - passed,
    }
