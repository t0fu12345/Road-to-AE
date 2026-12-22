from pathlib import Path
import json

DATA_FILE = Path(__file__).parent / "tasks.json"

def load_tasks():
    try:
        if DATA_FILE.exists():
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                tasks = json.load(f)
                return tasks
        else:
            return []
    except (FileNotFoundError, json.JSONDecodeError):
        print("File chưa tồn tại/hỏng cấu trúc")
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks,f,ensure_ascii=False,indent=2)