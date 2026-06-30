"""Actions module: logic for the menu actions (except export/import)."""

import re

# The four subjects every student has. Stored as a list so we can loop
# over them instead of repeating the same code four times.
SUBJECTS = ["spanish", "english", "social_studies", "science"]
PASSING_GRADE = 60


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------
def is_valid_name(name):
    """A name is valid if it is not empty and contains no digits."""
    if not name:
        return False
    return not any(character.isdigit() for character in name)


def is_valid_section(section):
    """A section is valid if it is one or two digits followed by a letter.

    Examples of valid sections: 10A, 11B, 7C.
    """
    return bool(re.fullmatch(r"\d{1,2}[A-Za-z]", section))


def student_exists(students, name, section):
    """Return True if a student with the same name and section already exists."""
    for student in students:
        same_name = student["name"].lower() == name.lower()
        same_section = student["section"].upper() == section.upper()
        if same_name and same_section:
            return True
    return False


def read_grade(subject):
    """Ask for a grade and keep asking until it is a number between 0 and 100."""
    while True:
        raw_grade = input(f"  {subject.replace('_', ' ').title()} grade (0-100): ").strip()
        try:
            grade = float(raw_grade)
        except ValueError:
            print("  That is not a number. Try again.")
            continue

        if 0 <= grade <= 100:
            return grade
        print("  The grade must be between 0 and 100. Try again.")


def read_valid_name():
    """Ask for a full name until a valid one is entered."""
    while True:
        name = input("Full name: ").strip()
        if is_valid_name(name):
            return name
        print("Invalid name. It cannot be empty or contain numbers.")


def read_valid_section():
    """Ask for a section until a valid one is entered."""
    while True:
        section = input("Section (example: 11B): ").strip()
        if is_valid_section(section):
            return section.upper()
        print("Invalid section. Use a format like 10A or 11B.")


# ---------------------------------------------------------------------------
# Calculations
# ---------------------------------------------------------------------------
def calculate_average(student):
    """Return the average of a student's four subject grades."""
    total = sum(student[subject] for subject in SUBJECTS)
    return total / len(SUBJECTS)


def get_failed_subjects(student):
    """Return a list of (subject, grade) tuples below the passing grade."""
    return [
        (subject, student[subject])
        for subject in SUBJECTS
        if student[subject] < PASSING_GRADE
    ]


# ---------------------------------------------------------------------------
# Menu actions
# ---------------------------------------------------------------------------
def add_students(students):
    """Ask how many students to add, then read each one's data."""
    while True:
        raw_amount = input("How many students do you want to add? ").strip()
        if raw_amount.isdigit() and int(raw_amount) > 0:
            amount = int(raw_amount)
            break
        print("Please enter a positive whole number.")

    for index in range(1, amount + 1):
        print(f"\n--- Student {index} of {amount} ---")

        # Keep asking for name + section until they are valid and not duplicated.
        while True:
            name = read_valid_name()
            section = read_valid_section()
            if student_exists(students, name, section):
                print("A student with that name and section already exists. Try again.")
                continue
            break

        student = {"name": name, "section": section}
        for subject in SUBJECTS:
            student[subject] = read_grade(subject)

        students.append(student)
        print(f"Student '{name}' added successfully.")


def view_all_students(students):
    """Print the information of every registered student."""
    if not students:
        print("There are no students registered yet.")
        return

    print("\n----- ALL STUDENTS -----")
    for student in students:
        print(f"\nName: {student['name']}")
        print(f"Section: {student['section']}")
        for subject in SUBJECTS:
            print(f"  {subject.replace('_', ' ').title()}: {student[subject]:.2f}")
        print(f"  Average: {calculate_average(student):.2f}")


def view_top_three(students):
    """Print the three students with the highest average."""
    if not students:
        print("There are no students registered yet.")
        return

    ranked = sorted(students, key=calculate_average, reverse=True)
    print("\n----- TOP 3 STUDENTS -----")
    for position, student in enumerate(ranked[:3], start=1):
        average = calculate_average(student)
        print(f"{position}. {student['name']} ({student['section']}) - Average: {average:.2f}")


def view_overall_average(students):
    """Print the average of all students' averages."""
    if not students:
        print("There are no students registered yet.")
        return

    averages = [calculate_average(student) for student in students]
    overall = sum(averages) / len(averages)
    print(f"\nOverall grade average across all students: {overall:.2f}")


def view_failing_students(students):
    """Print students that have at least one subject below the passing grade."""
    if not students:
        print("There are no students registered yet.")
        return

    failing_found = False
    print("\n----- FAILING STUDENTS -----")
    for student in students:
        failed_subjects = get_failed_subjects(student)
        if failed_subjects:
            failing_found = True
            print(f"\nName: {student['name']}")
            print(f"Section: {student['section']}")
            print("Failed subjects:")
            for subject, grade in failed_subjects:
                print(f"  {subject.replace('_', ' ').title()}: {grade:.2f}")

    if not failing_found:
        print("No students are currently failing any subject.")


def delete_student(students):
    """Delete a student by name and section, asking for confirmation first."""
    if not students:
        print("There are no students registered yet.")
        return

    name = input("Full name of the student to delete: ").strip()
    section = input("Section of the student to delete: ").strip().upper()

    if not student_exists(students, name, section):
        print("No student found with that name and section.")
        return

    confirmation = input(f"Are you sure you want to delete '{name}' ({section})? (y/n): ").strip().lower()
    if confirmation != "y":
        print("Deletion cancelled.")
        return

    for student in students:
        same_name = student["name"].lower() == name.lower()
        same_section = student["section"].upper() == section
        if same_name and same_section:
            students.remove(student)
            print("Student deleted successfully.")
            return
