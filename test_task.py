import unittest
import os
import json
from task import add_task, complete_task, delete_task, list_tasks, DATA_FILE

class TestTaskCLI(unittest.TestCase):

    def setUp(self):
        # 每次测试前清理数据文件，确保环境纯净
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)

    def tearDown(self):
        # 测试结束后清理
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)

    def _load_data(self):
        if not os.path.exists(DATA_FILE):
            return []
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)

    def test_add_task(self):
        add_task("Test Task 1")
        data = self._load_data()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['description'], "Test Task 1")
        self.assertEqual(data[0]['status'], "pending")

    def test_complete_task(self):
        add_task("Task to complete")
        data = self._load_data()
        task_id = data[0]['id']
        
        complete_task(task_id)
        
        data = self._load_data()
        self.assertEqual(data[0]['status'], "completed")

    def test_delete_task(self):
        add_task("Task to delete")
        data = self._load_data()
        task_id = data[0]['id']
        
        delete_task(task_id)
        
        data = self._load_data()
        self.assertEqual(len(data), 0)

    def test_id_increment(self):
        add_task("Task 1")
        add_task("Task 2")
        data = self._load_data()
        self.assertEqual(data[0]['id'], 1)
        self.assertEqual(data[1]['id'], 2)

if __name__ == '__main__':
    unittest.main()
