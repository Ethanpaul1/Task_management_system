from datetime import datetime

def validate_task_title(title):
    if not title or len(title) == 0:
        print("Error: Title cannot be empty.")
        return False
    return True

def validate_task_description(description):
    if not description or len(description) == 0:
        print("Error: Description cannot be empty.")
        return False
    return True

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Invalid date. Use YYYY-MM-DD.")
        return False
