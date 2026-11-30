"""The text menu. Every action catches StudentRecordError, so a mistake never ends the program."""

from datetime import date

from attendance import record_attendance
from config import DATA_DIR, REPORTS_DIR
from errors import StudentRecordError
from marks import calculate_average, calculate_grade, has_passed, set_marks
from records import (add_student, delete_student, list_students, search_by_name,
                     search_student, update_student)
from reports import generate_class_report, generate_report, save_class_report, save_report_card
from sample_data import build_sample_students
from storage import append_student_record, load_data, save_data


def ask(prompt):
    return input(prompt).strip()


def split_list(text):
    return [item.strip() for item in text.split(",") if item.strip()]


def persist(ctx):
    """Save everything; a file problem is reported but does not stop the program."""
    try:
        save_data(ctx["students"], ctx["data_dir"])
    except StudentRecordError as error:
        print(f"Warning: changes were not saved to disk. {error}")


# ------------------------------------------------------------------ actions ---
def action_add(ctx):
    roll = ask("Roll number: ")
    name = ask("Full name: ")
    department = ask("Department: ")
    email = ask("Email (optional): ")
    record = add_student(ctx["students"], roll, name, department, email)
    try:
        append_student_record(record, ctx["data_dir"])
    except StudentRecordError as error:
        print(f"Warning: the record was not saved to disk. {error}")
    print(f"Student {record['roll_number']} - {record['name']} registered.")


def action_search(ctx):
    student = search_student(ctx["students"], ask("Roll number: "))
    print(f"{student['roll_number']} | {student['name']} | {student['department']} | "
          f"{student['email'] or 'no email'}")


def action_search_name(ctx):
    found = search_by_name(ctx["students"], ask("Name or part of a name: "))
    if not found:
        print("No matching students.")
    for number, student in enumerate(found, start=1):
        print(f"{number}. {student['roll_number']} - {student['name']} ({student['department']})")


def action_update(ctx):
    roll = ask("Roll number to update: ")
    current = search_student(ctx["students"], roll)
    print("Leave a field blank to keep its current value.")
    name = ask(f"Name [{current['name']}]: ")
    department = ask(f"Department [{current['department']}]: ")
    email = ask(f"Email [{current['email'] or 'none'}]: ")
    update_student(ctx["students"], roll, name or None, department or None, email or None)
    persist(ctx)
    print("Student record updated.")


def action_delete(ctx):
    roll = ask("Roll number to delete: ")
    student = search_student(ctx["students"], roll)
    if ask(f"Delete {student['name']} and all their marks and attendance? (y/n): ").lower() != "y":
        print("Cancelled.")
        return
    delete_student(ctx["students"], roll)
    persist(ctx)
    print("Student record deleted.")


def action_list(ctx):
    students = list_students(ctx["students"])
    if not students:
        print("No students registered.")
    for number, student in enumerate(students, start=1):
        print(f"{number:>2}. {student['roll_number']:<8}{student['name']:<22}{student['department']}")
    print(f"Total students: {len(students)}")


def action_marks(ctx):
    student = search_student(ctx["students"], ask("Roll number: "))
    subjects = split_list(ask("Subjects, comma-separated (e.g. Python, DBMS): "))
    marks = split_list(ask("Marks in the same order, comma-separated (e.g. 85, 78): "))
    set_marks(student, subjects, marks)
    persist(ctx)
    print(f"Marks recorded for {len(subjects)} subject(s).")


def action_average(ctx):
    student = search_student(ctx["students"], ask("Roll number: "))
    average = calculate_average(student)
    print(f"Average: {average:.2f} | Grade: {calculate_grade(average)} | "
          f"Result: {'Pass' if has_passed(student) else 'Fail'}")


def action_attendance(ctx):
    student = search_student(ctx["students"], ask("Roll number: "))
    day = ask("Date YYYY-MM-DD [today]: ") or date.today().isoformat()
    status = ask("Present or Absent (P/A): ")
    record_attendance(student, day, status)
    persist(ctx)
    print("Attendance recorded.")


def action_report(ctx):
    print(generate_report(search_student(ctx["students"], ask("Roll number: "))))


def action_save_report_card(ctx):
    student = search_student(ctx["students"], ask("Roll number: "))
    print("Report card saved to", save_report_card(student, ctx["reports_dir"]))


def action_class_report(ctx):
    print(generate_class_report(ctx["students"]))
    if ask("Save this class report to a file? (y/n): ").lower() == "y":
        print("Saved to", save_class_report(ctx["students"], ctx["reports_dir"]))


def action_save(ctx):
    save_data(ctx["students"], ctx["data_dir"])
    print("Data saved to", ctx["data_dir"])


def action_load(ctx):
    ctx["students"], warnings = load_data(ctx["data_dir"])
    for warning in warnings:
        print("Warning:", warning)
    print(f"Loaded {len(ctx['students'])} student(s).")


def action_sample(ctx):
    ctx["students"] = build_sample_students()
    persist(ctx)
    print(f"Sample data loaded and saved: {len(ctx['students'])} students.")


MENU = {
    "1": ("Add student", action_add),
    "2": ("Search student by roll number", action_search),
    "3": ("Search student by name", action_search_name),
    "4": ("Update student", action_update),
    "5": ("Delete student", action_delete),
    "6": ("List all students", action_list),
    "7": ("Enter marks", action_marks),
    "8": ("Calculate average and grade", action_average),
    "9": ("Record attendance", action_attendance),
    "10": ("Show student report card", action_report),
    "11": ("Save report card to a file", action_save_report_card),
    "12": ("Class report and ranking", action_class_report),
    "13": ("Save data now", action_save),
    "14": ("Reload data from files", action_load),
    "15": ("Load sample data", action_sample),
    "0": ("Exit", None),
}


def menu_text():
    lines = ["", "====== STUDENT RECORD MANAGEMENT SYSTEM (Version 3) ======"]
    for key in sorted(MENU, key=lambda k: (k == "0", int(k))):
        lines.append(f"{key:>2}. {MENU[key][0]}")
    return "\n".join(lines)


def run(data_dir=DATA_DIR, reports_dir=REPORTS_DIR):
    """Load the saved records, then repeat the menu until the user exits."""
    ctx = {"students": {}, "data_dir": data_dir, "reports_dir": reports_dir}
    try:
        ctx["students"], warnings = load_data(data_dir)
        for warning in warnings:
            print("Warning:", warning)
        print(f"Loaded {len(ctx['students'])} student record(s) from {data_dir}")
    except StudentRecordError as error:
        print(f"Warning: could not load saved data. {error} Starting with no records.")

    while True:
        print(menu_text())
        choice = ask("Choose an option: ")
        if choice == "0":
            print("Thank you for using the system. Your records are saved.")
            return
        if choice not in MENU:
            print(f"Invalid choice '{choice}'. Enter a number from the menu (0-15).")
            continue
        try:
            MENU[choice][1](ctx)
        except StudentRecordError as error:
            print(f"Error: {error}")
        except Exception as error:      # last resort: report and keep the program alive
            print(f"Unexpected problem ({type(error).__name__}: {error}). Please report it.")
