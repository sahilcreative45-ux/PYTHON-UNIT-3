"""
Student Record and Academic Management System - Version 3
Modular programming and persistent data management

Student: Sahil Bhakare | PRN: 2126UDSM1037

Run from the project folder:  python src/main.py
Records are stored in data/ and report cards in reports/.
"""

from menu import run


def main():
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram closed.")


if __name__ == "__main__":
    main()
