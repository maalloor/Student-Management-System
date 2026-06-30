"""Menu module: everything related to the options menu."""

# Each key is the option number, each value is the text shown to the user.
MENU_OPTIONS = {
    1: "Add students",
    2: "View all students",
    3: "View top 3 students (by average)",
    4: "View overall grade average",
    5: "View failing students",
    6: "Delete a student",
    7: "Export data to CSV",
    8: "Import data from CSV",
    0: "Exit",
}


def display_menu():
    """Print the menu options on screen."""
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    for option, label in MENU_OPTIONS.items():
        print(f"  {option}. {label}")
    print("=====================================")


def get_menu_choice():
    """Ask for a menu option and keep asking until a valid one is entered."""
    while True:
        raw_choice = input("Select an option: ").strip()
        if not raw_choice.isdigit():
            print("Invalid option. Please enter a number from the menu.")
            continue

        choice = int(raw_choice)
        if choice in MENU_OPTIONS:
            return choice

        print("Invalid option. Please choose one of the listed numbers.")
