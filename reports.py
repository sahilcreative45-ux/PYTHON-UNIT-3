"""Report generation: on screen and as report-card files."""

from attendance import attendance_summary
from errors import DataFileError
from marks import (calculate_average, calculate_grade, class_statistics, has_passed,
                   highest_and_lowest, rank_students)
from records import list_students
from validation import validate_roll_number

LINE = "=" * 50
THIN = "-" * 50


def generate_report(student):
    """Return the report card for one student as text."""
    lines = [LINE, "STUDENT REPORT CARD", LINE,
             f"Roll number : {student['roll_number']}",
             f"Name        : {student['name']}",
             f"Department  : {student['department']}",
             f"Email       : {student['email'] or 'not provided'}",
             THIN, f"{'No.':<5}{'Subject':<30}{'Marks':>8}"]
    marks = student["marks"]
    if marks:
        for number, (subject, value) in enumerate(sorted(marks.items()), start=1):
            lines.append(f"{number:<5}{subject:<30}{value:>8g}")
        best, worst = highest_and_lowest(student)
        average = calculate_average(student)
        lines += [THIN,
                  f"Total marks : {sum(marks.values()):g} out of {len(marks) * 100}",
                  f"Average     : {average:.2f}",
                  f"Highest     : {best[0]} ({best[1]:g})",
                  f"Lowest      : {worst[0]} ({worst[1]:g})",
                  f"Grade       : {calculate_grade(average)}",
                  f"Result      : {'Pass' if has_passed(student) else 'Fail'}"]
    else:
        lines += ["No marks recorded.", THIN]
    present, days, percentage, status = attendance_summary(student)
    lines += [f"Attendance  : {percentage:.1f}% ({present} of {days} days) - {status}", LINE]
    return "\n".join(lines)


def generate_class_report(students):
    """Return the class report (statistics and ranking) as text."""
    stats = class_statistics(students)
    lines = [LINE, "CLASS REPORT", LINE,
             f"Students        : {stats['students']} (with marks: {stats['with_marks']})"]
    if stats["class_average"] is None:
        lines.append("No marks recorded yet.")
    else:
        lines += [f"Class average   : {stats['class_average']:.2f}",
                  f"Highest average : {stats['highest'][0]} ({stats['highest'][1]:.2f})",
                  f"Lowest average  : {stats['lowest'][0]} ({stats['lowest'][1]:.2f})",
                  f"Passed / Failed : {stats['passed']} / {stats['failed']}",
                  "Grades          : " + ", ".join(f"{g}: {n}" for g, n in stats["grades"].items()),
                  THIN, f"{'Rank':<6}{'Roll':<10}{'Name':<24}{'Average':>8}  Grade"]
        for rank, student, average in rank_students(students):
            lines.append(f"{rank:<6}{student['roll_number']:<10}{student['name']:<24}"
                         f"{average:>8.2f}  {calculate_grade(average)}")
    low = [s["roll_number"] for s in list_students(students)
           if s["attendance"] and attendance_summary(s)[3] == "Low"]
    lines += [THIN, "Low attendance  : " + (", ".join(low) if low else "none"), LINE]
    return "\n".join(lines)


def _write(path, text):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
    except OSError as error:
        raise DataFileError(f"Cannot write {path.name}: {error}") from error
    return path


def save_report_card(student, reports_dir):
    """Write reports/<roll>_report_card.txt and return its path."""
    roll = validate_roll_number(student["roll_number"])
    return _write(reports_dir / f"{roll}_report_card.txt", generate_report(student))


def save_class_report(students, reports_dir):
    return _write(reports_dir / "class_report.txt", generate_class_report(students))
