#!/usr/bin/env python3
import click
import os

DATA_FILE = os.path.expanduser("~/.todo_cli.txt")
DELIM = "||"

def load_data():
    if not os.path.exists(DATA_FILE):
        return 1, {}
    with open(DATA_FILE, "r") as f:
        lines = [ln.rstrip("\n") for ln in f]
    if not lines:
        return 1, {}
    try:
        latest = int(lines[0])
    except ValueError:
        raise RuntimeError("Corrupted todo file: first line must be integer")
    tasks = {}
    for line in lines[1:]:
        if DELIM in line:
            tid_str, text = line.split(DELIM, 1)
            try:
                tid = int(tid_str)
            except ValueError:
                continue
            tasks[tid] = text
    return latest, tasks

def save_data(latest, tasks):
    with open(DATA_FILE, "w") as f:
        f.write(str(latest) + "\n")
        for tid, text in sorted(tasks.items()):
            f.write(f"{tid}{DELIM}{text}\n")

@click.group()
def cli():
    """Simple CLI todo app."""
    pass

@cli.command("list")
def list_tasks():
    """List all tasks."""
    latest, tasks = load_data()
    if not tasks:
        click.echo("No tasks yet.")
        return
    click.echo("Your tasks:")
    for tid, text in sorted(tasks.items()):
        click.echo(f"[{tid}] {text}")

@cli.command("add")
@click.argument("task_text", nargs=-1)
def add_task(task_text):
    """Add a new task."""
    text = " ".join(task_text).strip()
    if not text:
        click.echo("Cannot add empty task.")
        return
    latest, tasks = load_data()
    tasks[latest] = text
    click.echo(f"Added task {latest}: {text}")
    save_data(latest + 1, tasks)

@cli.command("done")
@click.argument("task_id", type=int)
def remove_task(task_id):
    """Delete a task by ID."""
    latest, tasks = load_data()
    if task_id not in tasks:
        click.echo(f"No task with ID {task_id}.")
        return
    removed = tasks.pop(task_id)
    click.echo(f"Removed task {task_id}: {removed}")
    save_data(latest, tasks)

if __name__ == "__main__":
    cli()
