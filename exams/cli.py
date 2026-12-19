from .services import add_exam, list_exams, delete_exam, exam_average
def exams_menu():
    while True:
        print(f"""----EXAM-MENU---- 
        1. Add Exam
        2. View Exam
        3. Delete Exam
        4. Subject Exam Summary
        5. Main Menu""")
        try:
            choice = int(input("Enter your choice: "))
            if 0 < choice < 6:
                if choice == 1:
                    add_exam_cli()
                elif choice == 2:
                    view_exam_cli()
                elif choice == 3:
                    delete_exam_cli()
                elif choice == 4:
                    subject_exam_summary_cli()
                elif choice == 5:
                    print("Returning to main menu.")
                    break
            else:
                print("Enter a choice from 1 to 5")
        except ValueError:
            print("Enter a valid integer")
def add_exam_cli():
    subject = input("Enter subject of exam: ")
    topic = input(f"On what topic was {subject} exam taken? Enter mixed for combined exam: ")
    date = input("Enter date of exam in the format of DD-MM-YYYY: ")
    print(f"""----IMPORTANCE-OPTIONS----
    1. LOW
    2. MEDIUM
    3. HIGH
    4. CRITICAL""")
    try:
        imp_choice = int(input("Enter choice of your Importance: "))
        if imp_choice == 1:
            importance = "low"
        elif imp_choice == 2:
            importance = "mid"
        elif imp_choice == 3:
            importance = "high"
        elif imp_choice == 4:
            importance = "critical"
        else:
            print("Enter choice from 1 to 4")
            return
    except ValueError:
        print("Enter a valid integer")
        return
    try:
        marks_obtained = int(input("Enter marks obtained: "))
        if marks_obtained < 0:
            print("Invalid marks")
            return 
    except ValueError:
        print("Enter a valid marks")
        return
    try:
        total_marks = int(input("Enter total marks: "))
        if total_marks <= 0 or total_marks < marks_obtained:
            print("Invalid marks")
            return
    except ValueError:
        print("Enter valid marks")
        return 
    result = add_exam(subject, topic, date, marks_obtained, total_marks, importance)
    if result:
        print("Exam added successfully")
    else:
        print("Unsuccessful in adding exams")
def view_exam_cli():
    exams = list_exams()
    if not exams:
        print("No exams found")
    else:
        for index, exam in enumerate(exams, start=1):
            percentage = (exam["marks_obtained"] / exam["total_marks"]) * 100
            print(f"{index}. ID: {exam['id']} | {exam['subject']} | {exam['topic']} | {exam['marks_obtained']}/{exam['total_marks']} | {exam['date']} | {exam['importance']} | {percentage:.1f}%")
def delete_exam_cli():
    try: 
        exam_id = int(input("Enter the id of exam you want to delete: "))
    except ValueError:
        print("ID should be an integer")
        return
    result = delete_exam(exam_id)
    if result:
        print("Exam deleted successfully")
    else:
        print("Exam could not be deleted")
def subject_exam_summary_cli():
    averages = exam_average()
    if not averages:
        print("No exams found")
    else:
        for subject, average in averages.items():
            print(f"{subject}: {average:.1f}%")

