from core.dashboard import recommended, subjects, tasks, study, exams, notes, analytics, settings


def show_main_menu(name):
    print(f"""
Hello {name}!

What would you like to do?

    1. Recommended
    2. Subjects
    3. Tasks
    4. Study
    5. Exams
    6. Notes
    7. Analytics
    8. Settings
    9. Exit""")
    try:
        choice = int(input("Enter the number of your choice: "))
    except ValueError:
        print("Please enter a number from 1 to 9.")
        return True, name
    if 0 < choice < 10:
        if choice == 1:
            recommended()
        elif choice == 2:
            subjects()
        elif choice == 3:
            tasks()
        elif choice == 4:
            study()
        elif choice == 5:
            exams()
        elif choice == 6:
            notes()
        elif choice == 7:
            analytics()
        elif choice == 8:
            name = settings(name)
        elif choice == 9:
            print("Goodbye!")
            return False, name
        return True, name
    else:
        print("Enter a value from 1 to 9.")
        return True, name
