from .services import subject_statistics, task_statistics, study_statistics, exam_statistics


def analytics_menu():
    while True:
        print(f"""----ANALYTICS-MENU----
        1. Subject Analytics
        2. Task Analytics
        3. Study Analytics
        4. Exam Analytics
        5. Main Menu""")
        try:
            choice = int(input("Enter your choice: "))
            if 0 < choice < 6:
                if choice == 1:
                    data = subject_statistics()
                    print(f"Total Subjects: {data['total_subjects']}")
                    for name in data['subjects']:
                        print(f"  - {name}")
                elif choice == 2:
                    data = task_statistics()
                    print(f"Total Tasks:     {data['total_tasks']}")
                    print(f"Pending:         {data['pending_tasks']}")
                    print(f"Completed:       {data['completed_tasks']}")
                elif choice == 3:
                    data = study_statistics()
                    total = data['total_study_time']
                    print(f"Total Sessions:  {data['total_sessions']}")
                    print(f"Total Time:      {total} minutes ({total / 60:.2f} hours)")
                    for subject, mins in data['subject_study_time'].items():
                        print(f"  {subject}: {mins} minutes")
                elif choice == 4:
                    data = exam_statistics()
                    if not data['subject_averages']:
                        print("No exam data found.")
                    else:
                        for subject, avg in data['subject_averages'].items():
                            print(f"  {subject}: {avg:.1f}%")
                elif choice == 5:
                    print("Returning to main menu.")
                    break
            else:
                print("Enter an integer from 1 to 5")
        except ValueError:
            print("Enter a valid integer")
