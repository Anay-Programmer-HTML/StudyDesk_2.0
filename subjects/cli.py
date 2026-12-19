from .services import create_subject, list_subjects, delete_subject
def subjects_menu():
    while True:
        print("\n====== SUBJECTS MENU ======")
        print("1. Add Subject")
        print("2. View Subjects")
        print("3. Delete Subject")
        print("4. Main Menu")
        try:
            choice = int(input("Enter your choice number: "))
            if 0 < choice < 5:
                if choice == 1:
                    add_subject_cli()
                elif choice == 2:
                    view_subjects_cli()
                elif choice == 3:
                    delete_subject_cli()
                elif choice == 4:
                    print("Goodbye")
                    break
            else: 
                print(f"""Choice isn't between 1 and 4. Your choice: {choice}""")
        except ValueError:
            print(f"Your choice is not an integer.")
def add_subject_cli():
    name = input("Enter your subject's name: ")
    result = create_subject(name)
    if result:
        print(f"Subject added successfully. Your subject name was {name}")
    else:
        print(f"Subject wasn't added due to invalid or existing subject name. Your subject name was {name}")
def view_subjects_cli():
    subjects = list_subjects()
    if not subjects:
        print("No subjects found")
    else:
        for index, subject in enumerate(subjects, start=1):
            print(f"{index}. {subject['name']}")
def delete_subject_cli():
    name = input("Enter the name of the subject to be deleted: ")
    result = delete_subject(name)
    if result:
        print(f"{name} subject was deleted")
    else:
        print(f"Subject wasn't deleted because it doesn't exist.")
