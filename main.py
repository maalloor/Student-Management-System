"""Main module: entry point of the student management system."""

import actions
import data
from menu import display_menu, get_menu_choice


def main():
    """Run the main program loop until the user chooses to exit."""
    students = []

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == 1:
            actions.add_students(students)
        elif choice == 2:
            actions.view_all_students(students)
        elif choice == 3:
            actions.view_top_three(students)
        elif choice == 4:
            actions.view_overall_average(students)
        elif choice == 5:
            actions.view_failing_students(students)
        elif choice == 6:
            actions.delete_student(students)
        elif choice == 7:
            data.export_to_csv(students)
        elif choice == 8:
            imported_students = data.import_from_csv()
            if imported_students:
                students = imported_students
        elif choice == 0:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
