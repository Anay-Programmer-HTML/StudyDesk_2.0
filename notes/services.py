from .repository import load_notes, save_notes
from datetime import datetime
def create_note(subject, title, content):
    data = load_notes()
    notes_list = data['notes']
    next_id = max((note["id"] for note in notes_list), default=0) + 1
    if not subject.strip():
        return False
    if not title.strip():
        return False
    if not content.strip():
        return False
    for note in notes_list:
        if note['title'].casefold() == title.strip().casefold() and note['subject'].casefold() == subject.strip().casefold():
            return False
    today = datetime.now().strftime("%d-%m-%Y")
    note = {
        "id": next_id,
        "subject": subject.strip(),
        "title": title.strip(),
        "content": content.strip(),
        "date": today
    }
    notes_list.append(note)
    return save_notes(data)
def list_notes():
    data = load_notes()
    notes_list = data["notes"]
    return notes_list
def get_note_by_id(note_id):
    data = load_notes()
    notes_list = data["notes"]
    for note in notes_list:
        if note['id'] == note_id:
            return note
    return None
def edit_note_by_id(note_id, new_content):
    data = load_notes()
    notes_list = data["notes"]
    for note in notes_list:
        if note['id'] == note_id:
            if not new_content.strip():
                return False
            else:
                note['content'] = new_content.strip()
            return save_notes(data)
    return False
def delete_note(note_id):
    data = load_notes()
    notes_list = data["notes"]
    for note in notes_list:
        if note["id"] == note_id:
            notes_list.remove(note)
            return save_notes(data)
    return False