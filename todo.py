import argparse
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List

DATA_FILE = Path(__file__).with_name("todo_data.json")


@dataclass
class Task:
    id: int
    title: str
    done: bool = False


def load_tasks() -> List[Task]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as file:
        raw_tasks = json.load(file)
    return [Task(**task) for task in raw_tasks]


def save_tasks(tasks: List[Task]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump([asdict(task) for task in tasks], file, indent=2)


def list_tasks() -> None:
    tasks = load_tasks()
    if not tasks:
        print("No tasks found. Add one with 'python todo.py add \"Task title\"'.")
        return

    for task in tasks:
        status = "✓" if task.done else " "
        print(f"[{status}] {task.id}: {task.title}")


def add_task(title: str) -> None:
    tasks = load_tasks()
    next_id = max((task.id for task in tasks), default=0) + 1
    tasks.append(Task(id=next_id, title=title))
    save_tasks(tasks)
    print(f"Added task {next_id}: {title}")


def delete_task(task_id: int) -> None:
    tasks = load_tasks()
    updated = [task for task in tasks if task.id != task_id]
    if len(updated) == len(tasks):
        print(f"Task {task_id} not found.")
        return
    save_tasks(updated)
    print(f"Deleted task {task_id}.")


def mark_done(task_id: int) -> None:
    tasks = load_tasks()
    for task in tasks:
        if task.id == task_id:
            task.done = True
            save_tasks(tasks)
            print(f"Marked task {task_id} as done.")
            return
    print(f"Task {task_id} not found.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple command-line to-do list application.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List all tasks.")

    add_parser = subparsers.add_parser("add", help="Add a new task.")
    add_parser.add_argument("title", help="Title of the new task.")

    delete_parser = subparsers.add_parser("delete", help="Delete an existing task by id.")
    delete_parser.add_argument("id", type=int, help="ID of the task to delete.")

    done_parser = subparsers.add_parser("done", help="Mark an existing task as done by id.")
    done_parser.add_argument("id", type=int, help="ID of the task to mark as done.")

    args = parser.parse_args()

    if args.command == "list":
        list_tasks()
    elif args.command == "add":
        add_task(args.title)
    elif args.command == "delete":
        delete_task(args.id)
    elif args.command == "done":
        mark_done(args.id)


if __name__ == "__main__":
    main()
