import json
import os
from task import Task

TASKS_FILE = "tasks.json"

def load_tasks():
    tasks = []
    if not os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "w") as f:
            json.dump([], f)
        return tasks
    try:
        with open(TASKS_FILE, "r") as f:
            data = json.load(f)
            for item in data:
                tasks.append(Task.from_dict(item))
    except (FileNotFoundError, json.JSONDecodeError):
        tasks = []
    return tasks

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump([task.to_dict() for task in tasks], f, indent=2)