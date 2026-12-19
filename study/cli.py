from .services import log_session, list_sessions, delete_session, total_session_duration, subject_study_time, start_study_timer
def study_menu():
    while True:
        print(f""" -----STUDY SESSION MENU-----
        1. Log Study Session
        2. View Study Session
        3. Delete Study Session
        4. View Total study time
        5. Subject Study Summary
        6. Start a new study session using Timer
        7. Main Menu""")
        try:
            choice = int(input("Enter you choice number: "))
            if 0 < choice < 8:
                if choice == 1:
                    log_study_session_cli()
                elif choice == 2:
                    view_study_sessions_cli()
                elif choice == 3:
                    delete_study_sessions_cli()
                elif choice == 4:
                    view_total_study_time_cli()
                elif choice == 5:
                    display_subject_study_summary_cli()
                elif choice == 6:
                    start_study_timer_cli()
                elif choice == 7:
                    print("Goodbye.")
                    break
            else:
                print("Invalid integer")
        except ValueError:
            print("Choice should be an integer")
def log_study_session_cli():
    subject = input("What subject did you study? ")
    topic = input(f"In {subject} subject what topic did you study? ")
    try:
        duration = float(input(f"For how many minutes did you study {topic} in {subject}: "))
    except ValueError:
        print("Enter duration in integer minutes")
        return
    result = log_session(subject, topic, duration, method = "manual")
    if result:
        print("Succeeded in saving session")
    else:
        print("Unsuccessful in saving the session ")
def view_study_sessions_cli():
    sessions = list_sessions()
    if not sessions:
        print("No sessions found")
    else:
        for index, session in enumerate(sessions, start=1):
            print(f"{session['id']}. {session['subject']} | {session['topic']} | {session['duration']} mins | {session['date']} | {session['method']}")
def delete_study_sessions_cli():
    try: 
        session_id = int(input("Enter session id of session you want to delete: "))
    except ValueError:
        print("ID should be an integer")
        return
    result = delete_session(session_id)
    if result:
        print(f"Succeeded in deleting session {session_id}")
    else:
        print(f"Unsuccessful in deletion of session {session_id}")
def view_total_study_time_cli():
    total = total_session_duration()
    hours = int(total // 60)
    hour_label = "hour" if hours == 1 else "hours"
    remaining_mins = round(total % 60)
    print(f"Study duration is {hours} {hour_label} and {remaining_mins} minutes")
def display_subject_study_summary_cli():
    subject_totals = subject_study_time()
    if not subject_totals:
        print("No study session found")
        return
    for subject, duration in subject_totals.items():
        print(f"{subject}: {duration} minutes")
def start_study_timer_cli():
    subject = input("Enter the subject you want to study: ")
    topic = input(f"Enter the topic you want to study in {subject}: ")
    result = start_study_timer(subject, topic)
    if result:
        print("Session saved sucessfully")
    else:
        print("Unsuccessful in saving session")
    
