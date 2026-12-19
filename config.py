from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
SUBJECTS_FILE = DATA_DIR / "subjects.json"
TASKS_FILE = DATA_DIR / "tasks.json"
STUDY_SESSIONS_FILE = DATA_DIR / "study_sessions.json"
EXAMS_FILE = DATA_DIR / "exams.json"
NOTES_FILE = DATA_DIR / "notes.json"
USER_FILE = DATA_DIR / "user.json"
DATA_DIR.mkdir(exist_ok=True)