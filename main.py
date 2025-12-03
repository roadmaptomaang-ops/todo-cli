import argparse
import sys
from todo_cli.todo import TodoManager

def main():
    parser = argparse.ArgumentParser(description="To-Do List CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", type=str, help="Task description")

    # List command
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--all", action="store_true", help="Show all tasks including completed ones")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as completed")
    complete_parser.add_argument("id", type=int, help="Task ID")

    # Remove command
    remove_parser = subparsers.add_parser("remove", help="Remove a task")
    remove_parser.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()
    manager = TodoManager()

    if args.command == "add":
        task = manager.add_task(args.description)
        print(f"Task added: [{task['id']}] {task['description']}")

    elif args.command == "list":
        tasks = manager.list_tasks(show_all=args.all)
        if not tasks:
            print("No tasks found.")
        else:
            print(f"{'ID':<5} {'Status':<10} {'Description'}")
            print("-" * 40)
            for task in tasks:
                status = "Done" if task['completed'] else "Pending"
                print(f"{task['id']:<5} {status:<10} {task['description']}")

    elif args.command == "complete":
        task = manager.complete_task(args.id)
        if task:
            print(f"Task {task['id']} marked as completed.")
        else:
            print(f"Task with ID {args.id} not found.")

    elif args.command == "remove":
        task = manager.remove_task(args.id)
        if task:
            print(f"Task {task['id']} removed.")
        else:
            print(f"Task with ID {args.id} not found.")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
