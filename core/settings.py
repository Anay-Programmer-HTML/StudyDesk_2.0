from core.user import save_user_name


def settings_menu(name):
    while True:
        print("""
====== SETTINGS ======
1. Change Name
2. Back""")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a number from 1 to 2.")
            continue
        if choice == 1:
            name = change_name(name)
        elif choice == 2:
            print("Returning to main menu.")
            break
        else:
            print("Enter 1 or 2.")
    return name


def change_name(current_name):
    print(f"Current name: {current_name}")
    while True:
        new_name = input("Enter new name: ").strip()
        if new_name:
            save_user_name(new_name)
            print(f"Name changed to {new_name}.")
            return new_name
        else:
            print("Name cannot be empty.")
