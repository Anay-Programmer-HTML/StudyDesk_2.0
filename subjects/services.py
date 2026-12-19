from .repository import save_subjects, load_subjects
def create_subject(name):
    data = load_subjects()
    subjects_list = data["subjects"]
    if not name.strip():
        return False
    for subject in subjects_list:
        if subject["name"].casefold() == name.strip().casefold():
            return False
    subjects_list.append({"name": name.strip()})
    return save_subjects(data)
def list_subjects():
    data = load_subjects()
    subjects_list = data["subjects"]
    return subjects_list
def delete_subject(name):
    data = load_subjects()
    subjects_list = data["subjects"]
    for subject in subjects_list:
        if subject["name"].casefold() == name.strip().casefold():
            subjects_list.remove(subject)
            return save_subjects(data)
    return False