"""Data module: export and import of student data using CSV files."""

import csv
import os

from actions import SUBJECTS

CSV_FILE_NAME = "students.csv"
# Column order used both for writing and reading the CSV file.
CSV_HEADERS = ["name", "section"] + SUBJECTS


def export_to_csv(students):
    """Write all current students to a CSV file."""
    if not students:
        print("There are no students to export.")
        return

    with open(CSV_FILE_NAME, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=CSV_HEADERS)
        writer.writeheader()
        writer.writerows(students)

    print(f"Data exported successfully to '{CSV_FILE_NAME}'.")


def import_from_csv():
    """Read students from a previously exported CSV file.

    Returns a list of student dictionaries. If the file does not exist,
    it informs the user and returns an empty list.
    """
    if not os.path.exists(CSV_FILE_NAME):
        print(f"No exported file found ('{CSV_FILE_NAME}'). Please export data first.")
        return []

    students = []
    with open(CSV_FILE_NAME, mode="r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            student = {"name": row["name"], "section": row["section"]}
            # Grades are stored as text in the CSV, so convert them back to numbers.
            for subject in SUBJECTS:
                student[subject] = float(row[subject])
            students.append(student)

    print(f"Imported {len(students)} student(s) from '{CSV_FILE_NAME}'.")
    return students
