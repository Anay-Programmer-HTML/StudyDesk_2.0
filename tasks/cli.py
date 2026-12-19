from utils.validators import validate
from .services import create_task, list_tasks, delete_task, complete_task
def tasks_menu():
    while True:
        print(f"""-----TASKS-MENU----------
        1. Add Task
        2. View Tasks
        3. Mark Task as Completed
        4. Delete Task
        5. Main Menu""")
        try:
            choice = int(input("Enter your choice number: "))
            if 0 < choice < 6:
                if choice == 1:
                    add_task_cli()
                elif choice == 2:
                    view_tasks_cli()
                elif choice == 3:
                    mark_task_cli()
                elif choice == 4:
                    delete_task_cli()
                elif choice == 5:
                    print("Returning to main menu.")
                    break
            else:
                print("Invalid integer")
        except ValueError:
            print("Not a number")
def add_task_cli():
    name = input("Enter task name: ")
    subject = input("Enter the subject of your choice: ")
    due_date = input("Enter your due date of task in the form of DD-MM-YYYY: ")
    if not validate(due_date):
        print("Invalid date format. Please use DD-MM-YYYY.")
        return
    result = create_task(name, subject, due_date)
    if result:
        print("Task added successfully.")
    else:
        print("Task wasn't added. Name may be invalid or already exists.")
def view_tasks_cli():
    tasks = list_tasks()
    if not tasks:
        print("No tasks found")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['name']} | {task['subject']} | {task['due_date']} | {task['status']}")
def mark_task_cli():
    name = input("Enter task to be marked completed: ")
    result = complete_task(name)
    if result:
        print("Task marked as completed.")
    else:
        print("Task wasn't marked completed. Task may not exist.")
def delete_task_cli():
    name = input("Enter name of task to be deleted: ")
    subject = input("Enter subject of task to be deleted: ")
    result = delete_task(name, subject)
    if result:
        print("Task deleted successfully.")
    else:
        print("Task wasn't deleted. Task may not exist.")
