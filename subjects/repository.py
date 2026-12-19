import json
from config import SUBJECTS_FILE
def load_subjects():
    try:
        with open(SUBJECTS_FILE, "r") as file:
            data = json.load(file)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return {"subjects": []}
def save_subjects(subjects):
    try:
        with open(SUBJECTS_FILE, "w") as file:
            json.dump(subjects, file, indent=4)
        return True
    except OSError:
        return False