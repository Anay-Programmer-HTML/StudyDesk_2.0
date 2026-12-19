import json
from config import EXAMS_FILE
def load_exams():
    try:
        with open(EXAMS_FILE, "r") as file:
            data = json.load(file)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return {"exams": []}
def save_exams(data):
    try:
        with open(EXAMS_FILE, "w") as file:
            json.dump(data, file, indent=4)
        return True
    except OSError:
        return False