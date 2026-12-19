import json
from config import USER_FILE


def load_user_name():
    try:
        with open(USER_FILE, "r") as file:
            data = json.load(file)
            return data.get("name", "").strip()
    except (FileNotFoundError, json.JSONDecodeError):
        return ""


def save_user_name(name):
    try:
        with open(USER_FILE, "w") as file:
            json.dump({"name": name}, file, indent=4)
    except OSError:
        pass
