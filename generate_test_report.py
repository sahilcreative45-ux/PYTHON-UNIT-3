"""Runs every test and writes docs/Testing_Report.md from the real results.

Usage (from the project folder):  python tools/generate_test_report.py
"""

import platform
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))

CATEGORIES = [
    ("Unit", "Unit testing", "One function at a time, with values worked out by hand."),
    ("Module", "Module testing", "The functions of one module working together (records, marks, attendance, reports)."),
    ("FileStorage", "File testing", "Creating, reading, appending and updating the CSV and report files."),
    ("Exception", "Exception testing", "Bad input, missing records, missing or damaged files: the right error, and the program carries on."),
    ("Boundary", "Boundary testing", "Values exactly at, just inside and just outside every limit."),
    ("Integration", "Integration testing", "Whole keyboard sessions through the real menu, including restarting the program."),
]


class Collector(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.passed = set()

    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed.add(test.id())


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


def first_line(test):
    doc = (test._testMethodDoc or "").strip().splitlines()
    return (doc[0] if doc else test._testMethodName).replace("|", "/")


def main():
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    tests = list(flatten(suite))
    result = Collector()
    suite.run(result)

    summary, sections, total, ok = [], [], 0, 0
    for prefix, title, intro in CATEGORIES:
        group = [t for t in tests if type(t).__name__.startswith(prefix)]
        passed = sum(t.id() in result.passed for t in group)
        total, ok = total + len(group), ok + passed
        summary.append(f"| {title} | {len(group)} | {passed} | {len(group) - passed} |")
        rows = [f"## {title}", "", intro, "", "| Test | What it checks | Result |", "| --- | --- | --- |"]
        for t in group:
            status = "Pass" if t.id() in result.passed else "**FAIL**"
            rows.append(f"| `{type(t).__name__}.{t._testMethodName}` | {first_line(t)} | {status} |")
        sections.append("\n".join(rows))

    text = "\n".join([
        "# Testing Report", "",
        "**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037", "",
        f"Generated on {date.today():%d %B %Y} with Python {platform.python_version()}. "
        "Regenerate with `python tools/generate_test_report.py`; run the tests alone with "
        "`python -m unittest discover -s tests -v`.", "",
        "## Summary", "", "| Category | Tests | Passed | Failed |", "| --- | ---: | ---: | ---: |",
        *summary, f"| **Total** | **{total}** | **{ok}** | **{total - ok}** |", "",
        "\n\n".join(sections), "", DEBUGGING, MANUAL])
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "Testing_Report.md").write_text(text + "\n", encoding="utf-8")
    print(f"{ok}/{total} tests passed. Report written to docs/Testing_Report.md")
    return 0 if ok == total else 1


DEBUGGING = """## Debugging log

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
"""

MANUAL = """## Manual user testing checklist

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
"""

if __name__ == "__main__":
    sys.exit(main())
