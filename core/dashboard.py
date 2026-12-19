from random import choice
from exams.cli import exams_menu
from study.cli import study_menu
from subjects.cli import subjects_menu
from tasks.cli import tasks_menu
from notes.cli import notes_menu
from analytics.cli import analytics_menu
from core.settings import settings_menu

TIPS = [
    "See your analytics and track your progress!",
    "Add your subjects to get started.",
    "Add a task and complete it today!",
    "Log a study session and build your streak.",
    "Record your exam results and check your overall analytics.",
]


def recommended():
    print(f"\nTip: {choice(TIPS)}")


def subjects():
    subjects_menu()


def tasks():
    tasks_menu()


def study():
    study_menu()


def exams():
    exams_menu()


def notes():
    notes_menu()


def analytics():
    analytics_menu()


def settings(name):
    return settings_menu(name)
