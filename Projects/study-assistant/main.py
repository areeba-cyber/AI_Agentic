import json
import os

DATA_FILE = "study_data.json"


def load_data():
    """Load saved study data."""
    if not os.path.exists(DATA_FILE):
        return {
            "notes": [],
            "tasks": [],
            "completed": []
        }

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not load saved data.")
        return {
            "notes": [],
            "tasks": [],
            "completed": []
        }


def save_data(data):
    """Save study data in JSON format."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    except OSError:
        print("Error: Unable to save data.")


def add_note(data):
    title = input("Enter note title: ").strip()
    content = input("Enter note content: ").strip()

    if not title or not content:
        print("Title and content cannot be empty.")
        return

    data["notes"].append({
        "title": title,
        "content": content
    })

    save_data(data)
    print("Note saved successfully!")


def view_notes(data):
    if not data["notes"]:
        print("No notes available.")
        return

    for index, note in enumerate(data["notes"], start=1):
        print(f"\n{index}. {note['title']}")
        print(note["content"])


def add_task(data):
    task = input("Enter your study task: ").strip()

    if not task:
        print("Task cannot be empty.")
        return

    data["tasks"].append(task)
    save_data(data)

    print("Task added successfully!")


def view_tasks(data):
    if not data["tasks"]:
        print("No pending tasks.")
        return

    for index, task in enumerate(data["tasks"], start=1):
        print(f"{index}. {task}")


def complete_task(data):
    view_tasks(data)

    if not data["tasks"]:
        return

    try:
        number = int(input("Enter task number to complete: "))

        if number < 1 or number > len(data["tasks"]):
            print("Invalid task number.")
            return

        task = data["tasks"].pop(number - 1)
        data["completed"].append(task)

        save_data(data)
        print("Task completed!")

    except ValueError:
        print("Please enter a valid number.")


def show_progress(data):
    total = len(data["tasks"]) + len(data["completed"])
    completed = len(data["completed"])

    print("\n--- Study Progress ---")
    print(f"Total tasks: {total}")
    print(f"Completed: {completed}")
    print(f"Pending: {len(data['tasks'])}")

    if total:
        percentage = (completed / total) * 100
        print(f"Completion: {percentage:.1f}%")


def main():
    data = load_data()

    while True:
        print("\n===== STUDY ASSISTANT =====")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Add Task")
        print("4. View Tasks")
        print("5. Complete Task")
        print("6. Show Progress")
        print("7. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_note(data)

        elif choice == "2":
            view_notes(data)

        elif choice == "3":
            add_task(data)

        elif choice == "4":
            view_tasks(data)

        elif choice == "5":
            complete_task(data)

        elif choice == "6":
            show_progress(data)

        elif choice == "7":
            print("Goodbye! Keep learning.")
            break

        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
