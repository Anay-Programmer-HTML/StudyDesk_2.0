from core.menu import show_main_menu
from core.user import load_user_name, save_user_name


def get_or_create_user():
    name = load_user_name()
    if not name:
        print("\nWelcome to StudyDesk 2.0!")
        while True:
            name = input("Please enter your name: ").strip()
            if name:
                save_user_name(name)
                print(f"\nNice to meet you, {name}!")
                break
            else:
                print("Name cannot be empty.")
    return name


def run_app():
    print("==============================")
    print("       STUDYDESK 2.0")
    print("==============================")
    try:
        name = get_or_create_user()
        while True:
            keep_running, name = show_main_menu(name)
            if not keep_running:
                break
        print("\nThank you for using StudyDesk!")
    except KeyboardInterrupt:
        print("\n\nApplication interrupted.")
        print("Goodbye!")
