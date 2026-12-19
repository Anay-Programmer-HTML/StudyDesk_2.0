import json
from config import STUDY_SESSIONS_FILE
def load_sessions():
    try:
        with open(STUDY_SESSIONS_FILE, "r") as file:
            data = json.load(file)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return {"sessions": []}
def save_sessions(data):
    try:
        with open(STUDY_SESSIONS_FILE, "w") as file:
            json.dump(data, file, indent=4)
        return True
    except OSError:
        return False