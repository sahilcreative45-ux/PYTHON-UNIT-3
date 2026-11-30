# Built-in Functions Used

**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037

| Built-in | Purpose | Where it is used |
| --- | --- | --- |
| `sum()` | Total marks, average, count of present days, class average | `marks.calculate_average`, `marks.class_statistics`, `attendance.attendance_percentage`, `attendance.attendance_summary`, `reports.generate_report` |
| `max()` | Best subject of a student | `marks.highest_and_lowest` |
| `min()` | Weakest subject; pass test (lowest mark must be at least 40) | `marks.highest_and_lowest`, `marks.has_passed` |
| `len()` | Number of subjects, days, students; length checks | `marks.calculate_average`, `marks.set_marks`, `attendance.attendance_percentage`, `validation.*`, `menu.action_list` |
| `sorted()` | Roll-number order, ranking by average, alphabetical subjects, ordered file rows | `records.list_students`, `marks.rank_students`, `reports.generate_report`, `storage.save_data`, `menu.menu_text` |
| `zip()` | Pair each subject with its mark; pair dates with P/A patterns in the sample data | `marks.set_marks`, `sample_data.build_sample_students` |
| `enumerate()` | Numbered lists, ranks, and line numbers in file warnings | `marks.rank_students`, `reports.generate_report`, `menu.action_list`, `menu.action_search_name`, `storage._read_rows` |

Other built-ins used: `float()` (converting marks), `isinstance()` (rejecting booleans), `open()` with the `csv` module (file handling), `input()` and `print()` (menu), `set()` (checking that a file has the expected columns).

## Example: why built-ins help
Without built-ins the average needs a loop:
```python
total = 0
count = 0
for value in marks.values():
    total = total + value
    count = count + 1
average = total / count
```
With built-ins it is one line, and easier to read and test:
```python
average = sum(marks.values()) / len(marks)
```
