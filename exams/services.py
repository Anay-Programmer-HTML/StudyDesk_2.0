from utils.validators import validate
from .repository import load_exams, save_exams
def add_exam(subject, topic, date, marks_obtained, total_marks, importance):
    data = load_exams()
    exams_list = data['exams']
    next_id = max((exam["id"] for exam in exams_list), default=0) + 1
    if not subject.strip():
        return False
    if not topic.strip():
        return False
    if not date.strip():
        return False
    if not validate(date):
        return False
    if importance.strip().casefold() not in ("low", "mid", "high", "critical"):
        return False
    if 0 <= marks_obtained <= total_marks:
        exam = {
            "id": next_id,
            "subject": subject.strip(),
            "topic": topic.strip(),
            "date": date.strip(),
            "marks_obtained": marks_obtained,
            "total_marks": total_marks,
            "importance": importance.strip()
        }
        exams_list.append(exam)
        return save_exams(data)
    else:
        return False
def list_exams():
    data = load_exams()
    exams_list = data["exams"]
    return exams_list
def delete_exam(exam_id):
    data = load_exams()
    exams_list = data["exams"]
    for exam in exams_list:
        if exam["id"] == exam_id:
            exams_list.remove(exam)
            return save_exams(data)
    return False
def exam_average():
    exams_list = list_exams()
    exam_totals = {}
    exam_no = {}
    for exam in exams_list:
        subject = exam["subject"]
        marks = exam["marks_obtained"]
        highest_marks = exam["total_marks"]
        percentage = (marks / highest_marks) * 100
        if subject in exam_totals:
            exam_totals[subject] += percentage
            exam_no[subject] += 1
        else:
            exam_totals[subject] = percentage
            exam_no[subject] = 1
    subject_averages = {}
    for subject in exam_totals:
        average = exam_totals[subject] / exam_no[subject]
        subject_averages[subject] = average
        subject_averages[subject] = average

    return subject_averages
        