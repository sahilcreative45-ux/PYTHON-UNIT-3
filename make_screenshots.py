"""Renders real program output as terminal-style PNG images in screenshots/.

The program is run with scripted keyboard input (typed answers are echoed after each prompt, like a real
terminal) and the captured text is drawn with Matplotlib. Replace these with real screen captures
of your own run if your instructor requires them.

Usage (from the project folder):  python tools/make_screenshots.py
"""

import contextlib
import io
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from menu import run                     # noqa: E402
from sample_data import create_sample_files  # noqa: E402

SHOTS = ROOT / "screenshots"


def session(answers, fresh=True):
    """Run the menu with scripted answers inside the current folder; return what a terminal would show.
    By default the 8 sample students are restored first so every screenshot starts from the same data."""
    if fresh:
        import shutil
        shutil.rmtree("data", ignore_errors=True)
        shutil.rmtree("reports", ignore_errors=True)
        create_sample_files(Path("data"))
    queue = iter(answers)
    out = io.StringIO()

    def fake_input(prompt=""):
        answer = next(queue)
        print(prompt + answer)
        return answer

    with patch("builtins.input", fake_input), contextlib.redirect_stdout(out):
        run(Path("data"), Path("reports"))
    return out.getvalue()


def only_last_menu(text):
    """Drop repeated menu blocks except the first so screenshots stay readable."""
    lines, kept, skip = text.splitlines(), [], False
    seen_menu = False
    for line in lines:
        if line.startswith("====== STUDENT RECORD"):
            if seen_menu:
                skip = True
            seen_menu = True
        if skip:
            if line.startswith("Choose an option"):
                skip = False
                kept.append(line)
            continue
        kept.append(line)
    return "\n".join(kept)


def render(text, command, filename):
    lines = ([f"$ {command}"] if command else []) + text.rstrip("\n").splitlines()
    width = max(len(line) for line in lines)
    fig = plt.figure(figsize=(max(7, width * 0.082 + 0.6), len(lines) * 0.168 + 0.35), facecolor="#1e1e1e")
    fig.text(0.015, 0.985, "\n".join(lines), family="DejaVu Sans Mono", fontsize=9.5, color="#d4d4d4",
             va="top", ha="left", linespacing=1.25)
    SHOTS.mkdir(exist_ok=True)
    fig.savefig(SHOTS / filename, dpi=130, facecolor=fig.get_facecolor())
    plt.close(fig)
    print("wrote", SHOTS / filename)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        create_sample_files(Path("data"))
        cmd = "python src/main.py"

        render(session(["0"]), cmd, "01_main_menu.png")

        render(only_last_menu(session(["1", "S109", "Sahil Bhakare", "Data Science", "adarsh@example.edu", "6", "0"])),
               cmd, "02_register_student.png")

        render(only_last_menu(session(["10", "S104", "0"])), cmd, "03_report_card.png")

        render(only_last_menu(session(["12", "y", "0"])), cmd, "04_class_report.png")

        render(only_last_menu(session(["abc", "99", "2", "S!", "2", "S999", "7", "S101", "Python", "abc",
                                       "7", "S101", "Python,DBMS", "80", "9", "S101", "2026-12-31", "P", "0"])),
               cmd, "05_error_handling.png")

        with tempfile.TemporaryDirectory() as empty:
            os.chdir(empty)
            render(only_last_menu(session(["6", "0"], fresh=False)), cmd + "      (first run, no data files)", "06_missing_files.png")
            os.chdir(tmp)

        session(["0"])                       # restore the sample files
        shown = []
        for name, count in (("students.csv", 5), ("marks.csv", 6), ("attendance.csv", 5)):
            shown.append(f"$ head -{count} data/{name}")
            shown += (Path("data") / name).read_text(encoding="utf-8").splitlines()[:count]
            shown.append("")
        render("\n".join(shown), None, "07_data_files.png")

        text = only_last_menu(session(["11", "S103", "0"]))
        text += "\n\n$ cat reports/S103_report_card.txt\n" + Path("reports/S103_report_card.txt").read_text(encoding="utf-8")
        render(text, cmd, "08_report_card_saved.png")
        os.chdir(ROOT)


if __name__ == "__main__":
    main()
