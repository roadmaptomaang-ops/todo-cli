import unittest
import os
import json
from todo_cli.todo import TodoManager

class TestTodoManager(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_tasks.json"
        self.manager = TodoManager(storage_file=self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_add_task(self):
        task = self.manager.add_task("Test Task")
        self.assertEqual(task["description"], "Test Task")
        self.assertEqual(task["id"], 1)
        self.assertFalse(task["completed"])
        
        # Verify persistence
        with open(self.test_file, 'r') as f:
            data = json.load(f)
            self.assertEqual(len(data), 1)
            self.assertEqual(data[0]["description"], "Test Task")

    def test_list_tasks(self):
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        self.manager.complete_task(1)
        
        pending_tasks = self.manager.list_tasks(show_all=False)
        self.assertEqual(len(pending_tasks), 1)
        self.assertEqual(pending_tasks[0]["description"], "Task 2")
        
        all_tasks = self.manager.list_tasks(show_all=True)
        self.assertEqual(len(all_tasks), 2)

    def test_complete_task(self):
        self.manager.add_task("Task 1")
        result = self.manager.complete_task(1)
        self.assertTrue(result["completed"])
        
        # Verify persistence
        with open(self.test_file, 'r') as f:
            data = json.load(f)
            self.assertTrue(data[0]["completed"])

    def test_remove_task(self):
        self.manager.add_task("Task 1")
        result = self.manager.remove_task(1)
        self.assertEqual(result["description"], "Task 1")
        
        # Verify persistence
        with open(self.test_file, 'r') as f:
            data = json.load(f)
            self.assertEqual(len(data), 0)

if __name__ == "__main__":
    unittest.main()
