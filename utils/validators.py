from datetime import datetime
def validate(due_date):
    try:
        datetime.strptime(due_date, "%d-%m-%Y")
        return True
    except ValueError:
        return False