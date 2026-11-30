"""Attendance recording and calculation."""

from config import ATTENDANCE_MINIMUM
from validation import validate_date, validate_status


def record_attendance(student, day, status):
    """Record P (present) or A (absent) for a date; recording the same date again corrects it."""
    student["attendance"][validate_date(day)] = validate_status(status)


def attendance_percentage(student):
    """Percentage of recorded days on which the student was present (0.0 when no days recorded)."""
    days = student["attendance"]
    if not days:
        return 0.0
    present = sum(1 for status in days.values() if status == "P")
    return present / len(days) * 100


def attendance_status(student):
    if not student["attendance"]:
        return "No records"
    return "Satisfactory" if attendance_percentage(student) >= ATTENDANCE_MINIMUM else "Low"


def attendance_summary(student):
    """(days present, days recorded, percentage, status)."""
    days = student["attendance"]
    present = sum(1 for status in days.values() if status == "P")
    return present, len(days), attendance_percentage(student), attendance_status(student)
