"""Input validation. Each function returns a cleaned value or raises an error
from errors.py with a message that can be shown to the user."""

import math
import re
from datetime import date

from config import MAX_MARKS, MIN_MARKS, ROLL_MAX_LENGTH, ROLL_MIN_LENGTH
from errors import InvalidInputError, InvalidMarksError, InvalidRollNumberError

ROLL_PATTERN = re.compile(rf"^[A-Za-z0-9]{{{ROLL_MIN_LENGTH},{ROLL_MAX_LENGTH}}}$")
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z .'-]*$")
SUBJECT_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9 &+.-]*$")
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _collapse(text):
    return " ".join(str(text).split()) if text is not None else ""


def validate_roll_number(value):
    """Return the roll number in upper case, e.g. ' s101 ' -> 'S101'."""
    roll = _collapse(value)
    if not roll:
        raise InvalidRollNumberError("Roll number cannot be empty.")
    roll = roll.upper()
    if not ROLL_PATTERN.match(roll):
        raise InvalidRollNumberError(
            f"Incorrect roll number '{roll}'. Use {ROLL_MIN_LENGTH}-{ROLL_MAX_LENGTH} "
            "letters or digits, with no spaces or symbols.")
    return roll


def validate_name(value):
    name = _collapse(value)
    if not name:
        raise InvalidInputError("Name cannot be empty.")
    if len(name) > 50 or not NAME_PATTERN.match(name):
        raise InvalidInputError("Name must be up to 50 characters: letters, spaces, '.', apostrophe or '-'.")
    return name.title()


def validate_department(value):
    department = _collapse(value)
    if not department:
        raise InvalidInputError("Department cannot be empty.")
    if len(department) > 50:
        raise InvalidInputError("Department must be at most 50 characters.")
    return department


def validate_email(value):
    """Email is optional: blank is accepted, anything else must look like name@domain.tld."""
    email = _collapse(value)
    if email and not EMAIL_PATTERN.match(email):
        raise InvalidInputError(f"Invalid email address '{email}'.")
    return email


def validate_subject(value):
    subject = _collapse(value)
    if not subject:
        raise InvalidInputError("Subject name cannot be empty.")
    if len(subject) > 30 or not SUBJECT_PATTERN.match(subject):
        raise InvalidInputError(f"Invalid subject name '{subject}'.")
    return subject


def validate_marks(value):
    """Return marks as a float between MIN_MARKS and MAX_MARKS (inclusive)."""
    if isinstance(value, bool):
        raise InvalidMarksError("Marks must be a number.")
    try:
        marks = float(value)
    except (TypeError, ValueError):
        raise InvalidMarksError(f"Marks must be a number, not '{value}'.") from None
    if not math.isfinite(marks):
        raise InvalidMarksError("Marks must be a finite number.")
    if not MIN_MARKS <= marks <= MAX_MARKS:
        raise InvalidMarksError(f"Marks must be between {MIN_MARKS} and {MAX_MARKS} (got {marks:g}).")
    return marks


def validate_date(value):
    """Return an ISO date string (YYYY-MM-DD). Future dates are not allowed."""
    text = _collapse(value)
    try:
        day = date.fromisoformat(text)
    except ValueError:
        raise InvalidInputError(f"Invalid date '{text}'. Use the format YYYY-MM-DD.") from None
    if day > date.today():
        raise InvalidInputError("Attendance cannot be recorded for a future date.")
    return day.isoformat()


def validate_status(value):
    status = _collapse(value).upper()
    if status not in ("P", "A"):
        raise InvalidInputError("Attendance status must be P (present) or A (absent).")
    return status
