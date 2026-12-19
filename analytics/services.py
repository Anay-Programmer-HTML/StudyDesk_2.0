from subjects.services import list_subjects
from tasks.services import list_tasks
from study.services import total_session_duration, subject_study_time, list_sessions
from exams.services import exam_average
def subject_statistics():
    subjects_list = list_subjects()
    subject_names = []
    for subject in subjects_list:
        subject_names.append(subject["name"])
    return {
        "total_subjects": len(subjects_list),
        "subjects": subject_names
    }
def task_statistics():
    tasks_list = list_tasks()
    total_tasks = len(tasks_list)
    pending_tasks = 0
    completed_tasks = 0
    for task in tasks_list:
        if task["status"] == "pending":
            pending_tasks += 1
        elif task["status"] == "completed":
            completed_tasks += 1
    return {
        "total_tasks": total_tasks,
        "pending_tasks": pending_tasks,
        "completed_tasks": completed_tasks
    }
def study_statistics():
    total_time = total_session_duration()
    subject_times = subject_study_time()
    sessions = list_sessions()
    return {
        "total_study_time": total_time,
        "subject_study_time": subject_times,
        "total_sessions": len(sessions),
        "all_sessions": sessions
    }
def exam_statistics():
    averages = exam_average()
    return {
        "subject_averages": averages
    }