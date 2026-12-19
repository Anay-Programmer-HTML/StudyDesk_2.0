import json
from config import NOTES_FILE
def load_notes():
    try:
        with open(NOTES_FILE, "r") as file:
            data = json.load(file)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return {"notes": []}
def save_notes(notes):
    try:
        with open(NOTES_FILE, "w") as file:
            json.dump(notes, file, indent=4)
        return True
    except OSError:
        return False