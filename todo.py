import os
import json
from datetime import datetime

DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return {}, 1
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return data.get("tasks", {}), data.get("latest_id", 1)
    except json.JSONDecodeError:
        print("Corrupted tasks file. Starting fresh.")
        return {}, 1


def save_tasks(tasks, latest_id):
    with open(DATA_FILE, "w") as f:
        json.dump({"tasks": tasks, "latest_id": latest_id}, f, indent=4)


def print_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    print("\nYour Tasks")
    print("----------")
    for tid, info in tasks.items():
        print(f"{tid}. {info['text']}  ({info['created']})")
    print()


def add_task(tasks, latest_id):
    text = input("Enter task description: ").strip()
    if not text:
        print("Empty task discarded.")
        return latest_id

    tasks[str(latest_id)] = {
        "text": text,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    print(f"Added task {latest_id}.")
    return latest_id + 1


def delete_task(tasks):
    if not tasks:
        print("Nothing to delete.")
        return

    print_tasks(tasks)
    try:
        to_remove = input("Enter ID to delete: ").strip()
        if to_remove not in tasks:
            print("Invalid ID.")
            return
    except ValueError:
        print("Invalid input.")
        return

    removed = tasks.pop(to_remove)
    print(f"Deleted: {removed['text']}")


# MAIN LOOP
tasks, latest_id = load_tasks()

while True:
    print("\nMenu:")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Quit")

    choice = input("Pick an option: ").strip()

    if choice == "1":
        latest_id = add_task(tasks, latest_id)
        save_tasks(tasks, latest_id)

    elif choice == "2":
        print_tasks(tasks)

    elif choice == "3":
        delete_task(tasks)
        save_tasks(tasks, latest_id)

    elif choice == "4":
        print("Goodbye.")
        save_tasks(tasks, latest_id)
        break

    else:
        print("Invalid choice.") 