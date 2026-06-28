import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "✔" if task["done"] else "✘"
        print(f'{task["id"]}. {task["title"]} [{status}]')

def add_task(tasks):
    title = input("Enter task: ").strip()
    if not title:
        print("Task cannot be empty.")
        return

    task_id = tasks[-1]["id"] + 1 if tasks else 1
    tasks.append({
        "id": task_id,
        "title": title,
        "done": False
    })

    save_tasks(tasks)
    print("Task added successfully.")

def complete_task(tasks):
    try:
        task_id = int(input("Enter task ID to complete: "))
    except ValueError:
        print("Invalid input.")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task marked as completed.")
            return

    print("Task not found.")

def delete_task(tasks):
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid input.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted.")
            return

    print("Task not found.")

def menu():
    print("\n--- TO-DO APP ---")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

def main():
    tasks = load_tasks()

    while True:
        menu()
        choice = input("Choose option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

main()