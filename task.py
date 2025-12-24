import json
import argparse
import os
from datetime import datetime

DATA_FILE = 'tasks.json'

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)

def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task['id'] for task in tasks) + 1

def add_task(description):
    tasks = load_tasks()
    new_task = {
        'id': get_next_id(tasks),
        'description': description,
        'status': 'pending',
        'created_at': datetime.now().isoformat()
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added: [{new_task['id']}] {description}")

def list_tasks():
    tasks = load_tasks()
    pending_tasks = [t for t in tasks if t['status'] == 'pending']
    
    if not pending_tasks:
        print("No pending tasks.")
        return

    print(f"{'ID':<5} {'Description':<30} {'Created At'}")
    print("-" * 50)
    for t in pending_tasks:
        # Simple truncate for display
        desc = (t['description'][:27] + '...') if len(t['description']) > 27 else t['description']
        print(f"{t['id']:<5} {desc:<30} {t['created_at'][:10]}")

def complete_task(task_id):
    tasks = load_tasks()
    found = False
    for t in tasks:
        if t['id'] == task_id:
            t['status'] = 'completed'
            found = True
            print(f"Task {task_id} marked as completed.")
            break
    
    if not found:
        print(f"Task {task_id} not found.")
    else:
        save_tasks(tasks)

def delete_task(task_id):
    tasks = load_tasks()
    original_count = len(tasks)
    tasks = [t for t in tasks if t['id'] != task_id]
    
    if len(tasks) < original_count:
        save_tasks(tasks)
        print(f"Task {task_id} deleted.")
    else:
        print(f"Task {task_id} not found.")

def main():
    parser = argparse.ArgumentParser(description="Simple CLI Task Manager")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    parser_add = subparsers.add_parser('add', help='Add a new task')
    parser_add.add_argument('description', type=str, help='Task description')

    # List command
    parser_list = subparsers.add_parser('list', help='List pending tasks')

    # Done command
    parser_done = subparsers.add_parser('done', help='Mark task as done')
    parser_done.add_argument('id', type=int, help='Task ID')

    # Delete command
    parser_delete = subparsers.add_parser('delete', help='Delete a task')
    parser_delete.add_argument('id', type=int, help='Task ID')

    args = parser.parse_args()

    if args.command == 'add':
        add_task(args.description)
    elif args.command == 'list':
        list_tasks()
    elif args.command == 'done':
        complete_task(args.id)
    elif args.command == 'delete':
        delete_task(args.id)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
