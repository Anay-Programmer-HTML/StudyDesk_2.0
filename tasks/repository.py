import json
from config import TASKS_FILE
def load_tasks():
    try:
        with open(TASKS_FILE, "r") as file:
            data = json.load(file)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return {"tasks": []}
def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w") as file:
            json.dump(tasks, file, indent=4)
        return True
    except OSError:
        return False