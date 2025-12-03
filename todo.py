import json
import os
from typing import List, Dict, Optional

class TodoManager:
    def __init__(self, storage_file: str = "tasks.json"):
        self.storage_file = storage_file
        self.tasks: List[Dict] = self._load_tasks()

    def _load_tasks(self) -> List[Dict]:
        if not os.path.exists(self.storage_file):
            return []
        try:
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []

    def _save_tasks(self):
        with open(self.storage_file, 'w') as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self, description: str) -> Dict:
        task = {
            "id": len(self.tasks) + 1,
            "description": description,
            "completed": False
        }
        # Ensure ID uniqueness if tasks were removed
        if self.tasks:
            task["id"] = max(t["id"] for t in self.tasks) + 1
        else:
            task["id"] = 1
            
        self.tasks.append(task)
        self._save_tasks()
        return task

    def list_tasks(self, show_all: bool = False) -> List[Dict]:
        if show_all:
            return self.tasks
        return [t for t in self.tasks if not t["completed"]]

    def complete_task(self, task_id: int) -> Optional[Dict]:
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self._save_tasks()
                return task
        return None

    def remove_task(self, task_id: int) -> Optional[Dict]:
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                removed_task = self.tasks.pop(i)
                self._save_tasks()
                return removed_task
        return None
