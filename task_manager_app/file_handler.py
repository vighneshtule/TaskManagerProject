import json
import os
from .task import Task

# Resolve data path relative to the root task_manager_app folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
FILE_PATH = os.path.join(DATA_DIR, "tasks.json")

def ensure_file_exists():
    if not os.path.exists(DATA_DIR):
        try:
            os.makedirs(DATA_DIR)
        except OSError as e:
            print(f"Error creating data directory: {e}")
            
    if not os.path.exists(FILE_PATH):
        try:
            with open(FILE_PATH, 'w', encoding='utf-8') as f:
                json.dump([], f, indent=4)
        except Exception as e:
            print(f"Error initializing data file: {e}")

def load_tasks():
    ensure_file_exists()
    try:
        with open(FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
            if not content.strip():
                return []
            data = json.loads(content)
            return [Task.from_dict(item) for item in data]
    except json.JSONDecodeError:
        print("Error: tasks.json contains invalid JSON data.")
        return []
    except Exception as e:
        print(f"Error loading tasks: {e}")
        return []

def save_tasks(tasks):
    ensure_file_exists()
    try:
        data = [task.to_dict() for task in tasks]
        with open(FILE_PATH, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error saving tasks: {e}")
        return False
