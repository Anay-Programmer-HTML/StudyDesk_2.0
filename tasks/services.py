from .repository import save_tasks, load_tasks
def create_task(name, subject, due_date):
    data = load_tasks()
    tasks_list = data["tasks"]
    if not name.strip():
        return False
    for task in tasks_list:
        if task["name"].casefold() == name.strip().casefold():
            return False
    tasks_list.append({
        "name": name.strip(),
        "subject": subject.strip(),
        "due_date": due_date,
        "status": "pending"
    })
    return save_tasks(data)
def list_tasks():
    data = load_tasks()
    tasks_list = data["tasks"]
    return tasks_list
def delete_task(name, subject):
    data = load_tasks()
    tasks_list = data["tasks"]
    for task in tasks_list:
        if task["name"].casefold() == name.strip().casefold():
            if task["subject"].casefold() == subject.strip().casefold():
                tasks_list.remove(task)
                return save_tasks(data)
    return False
def complete_task(name):
    data = load_tasks()
    tasks_list = data["tasks"]
    if not name.strip():
        return False
    for task in tasks_list:
        if task["name"].casefold() == name.strip().casefold():
            task["status"] = "completed"
            return save_tasks(data)
    return False
