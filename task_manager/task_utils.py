from datetime import datetime
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []

def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
        task = {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        }
        tasks.append(task)
        print("Task added successfully!")
    except ValueError as e:
        print(str(e))

def mark_task_as_complete(index, tasks=tasks):
    index = index - 1  # CodeGrade sends 1-based index
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Error: Invalid task index.")

def view_pending_tasks(tasks=tasks):
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks.")
    else:
        for i, task in enumerate(pending, 1):
            print(f"{i}. {task['title']} - Due: {task['due_date']}")

def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
    else:
        completed = sum(1 for t in tasks if t["completed"])
        progress = (completed / len(tasks)) * 100
    return progress
