"""Custom exceptions. All of them inherit from StudentRecordError, so the menu can
catch one class and keep running."""


class StudentRecordError(Exception):
    """Base class for every error raised on purpose by this program."""


class InvalidRollNumberError(StudentRecordError):
    """The roll number is empty or has the wrong format."""


class InvalidMarksError(StudentRecordError):
    """Marks are not a number between 0 and 100."""


class InvalidInputError(StudentRecordError):
    """Any other bad value (name, email, date, subject, menu input ...)."""


class StudentNotFoundError(StudentRecordError):
    """No student has this roll number."""


class DuplicateStudentError(StudentRecordError):
    """A student with this roll number already exists."""


class NoMarksError(StudentRecordError):
    """The student has no marks recorded yet."""


class DataFileError(StudentRecordError):
    """A data or report file could not be written."""
