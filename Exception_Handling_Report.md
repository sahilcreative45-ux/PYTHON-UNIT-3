# Exception Handling Report

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

## 1. Approach
- Errors the program raises on purpose are defined in `src/errors.py` and all inherit from `StudentRecordError`.
- Functions **raise** the specific error where the rule is checked (mostly `validation.py`, `records.py`, `marks.py`, `storage.py`).
- `menu.run()` **handles** them: it catches `StudentRecordError`, prints `Error: <message>` and shows the menu again. A last `except Exception` shows "Unexpected problem" instead of ending the session.
- File problems are handled where the file is read (`load_data`), so one damaged file or row cannot stop start-up.
- Values are checked before anything is stored, so a failed operation changes nothing.

## 2. The five required cases
| Required case | Exception / handling | Example input | What the user sees |
| --- | --- | --- | --- |
| Invalid marks | `InvalidMarksError` | `abc`, `-5`, `101`, blank | `Error: Marks must be a number, not 'abc'.` / `Marks must be between 0 and 100 (got 101).` |
| Missing student records | `StudentNotFoundError` | roll number `S999` | `Error: No student found with roll number S999.` |
| Incorrect roll numbers | `InvalidRollNumberError` | `S!`, `AB`, empty, `S 101` | `Error: Incorrect roll number 'S!'. Use 3-15 letters or digits, with no spaces or symbols.` |
| Missing files | Created automatically by `ensure_data_files` | delete `data/marks.csv` | `Warning: marks.csv was missing - a new empty file was created.` |
| Invalid menu choices | Checked in `run()` | `abc`, `99`, blank, `-1` | `Invalid choice 'abc'. Enter a number from the menu (0-15).` |

## 3. All custom exceptions
See `Function_Library.md` (errors.py section) for the generated list. Summary:
| Exception | Raised when |
| --- | --- |
| `InvalidRollNumberError` | Roll number empty or not 3-15 letters/digits |
| `InvalidMarksError` | Marks not a finite number from 0 to 100; average outside 0-100 |
| `InvalidInputError` | Bad name, department, email, subject, date, attendance status, empty search text, mismatched subject and mark counts |
| `StudentNotFoundError` | Well-formed roll number that is not registered |
| `DuplicateStudentError` | Roll number already registered |
| `NoMarksError` | Average, result or highest/lowest requested for a student without marks |
| `DataFileError` | A data or report file/folder cannot be created or written |

## 4. Bad roll number versus missing student
`S!` and `S999` are different problems and get different messages: the first is a typing error (format), the second a valid roll number that is not registered. `search_student` checks the format first, then looks the roll number up.

## 5. File error behaviour
| Situation | Behaviour |
| --- | --- |
| Missing file(s) | Created with header; warning |
| Wrong header / unreadable file | File ignored; copy kept as `.bad`; warning |
| Invalid row | Row skipped; warning with line number; `.bad` copy |
| Cannot write (read-only or blocked folder) | `DataFileError`; menu shows "Warning: changes were not saved to disk"; work continues in memory |
| Failed save | The old file is untouched (temporary file deleted) |

## 6. Why a last-resort handler exists
The assignment asks that the program continues running even when errors occur. The final `except Exception` guarantees that an unforeseen problem (for example a bug) prints a message instead of ending the session. It is a safety net, not the normal path: every expected error has its own exception and message.

## 7. Tests
All in `Testing_Report.md`, mainly "Exception testing" (12 tests for input errors and 9 for files) and "Integration testing" (sessions where errors are typed and the program continues).
