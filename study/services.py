import time
from datetime import datetime
from .repository import save_sessions, load_sessions
def log_session(subject, topic, duration, method="manual"):
    data = load_sessions()
    sessions_list = data["sessions"]
    next_id = max((session["id"] for session in sessions_list), default=0) + 1
    if not subject.strip():
        return False
    if not topic.strip():
        return False
    if not isinstance(duration, (int, float)) or isinstance(duration, bool) or duration <= 0:
        return False
    if method not in ("manual", "timer"):
        return False
    today = datetime.now().strftime("%d-%m-%Y")
    session = {
        "id": next_id,
        "subject": subject.strip(),
        "topic": topic.strip(),
        "duration": duration,
        "date": today,
        "method": method
    }
    sessions_list.append(session)
    return save_sessions(data)
def list_sessions():
    data = load_sessions()
    sessions_list = data["sessions"]
    return sessions_list
def delete_session(session_id):
    data = load_sessions()
    sessions_list = data["sessions"]
    for session in sessions_list:
        if session["id"] == session_id:
            sessions_list.remove(session)
            return save_sessions(data)
    return False
def total_session_duration():
    sessions_list = list_sessions()
    total = 0
    for session in sessions_list:
        total += session["duration"]
    return total
def subject_study_time():
    sessions_list = list_sessions()
    subject_totals = {}
    for session in sessions_list:
        subject = session["subject"]
        duration = session["duration"]
        if subject in subject_totals:
            subject_totals[subject] += duration
        else:
            subject_totals[subject] = duration
    return subject_totals
def start_study_timer(subject, topic):
    start_time = time.monotonic()
    input("Press ENTER to stop the timer...")
    end_time = time.monotonic()
    elapsed = round((end_time - start_time) / 60, 2)
    result = log_session(subject, topic, elapsed, method="timer")
    return result
