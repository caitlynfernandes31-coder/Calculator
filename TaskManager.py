# Student Task Manager
# Created using Python

import json

FILE_NAME = "tasks.json"


# Load saved tasks
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# Save tasks
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Display tasks
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n------ Student Tasks ------")

    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task["done"] else "Pending"

        print(f"{i}. {task['name']}")
        print(f"   Subject: {task['subject']}")
        print(f"   Deadline: {task['deadline']}")
        print(f"   Status: {status}")
        print()


# Add a task
def add_task(tasks):

    print("\nAdd New Task")

    name = input("Enter task name: ")
    subject = input("Enter subject: ")
    deadline = input("Enter deadline: ")

    new_task = {
        "name": name,
        "subject": subject,
        "deadline": deadline,
        "done": False
    }

    tasks.append(new_task)

    save_tasks(tasks)

    print("Task added successfully!")


# Complete task
def complete_task(tasks):

    view_tasks(tasks)

    if tasks:
        number = int(input("Enter task number completed: "))

        if 1 <= number <= len(tasks):
            tasks[number-1]["done"] = True
            save_tasks(tasks)

            print("Task marked as completed!")

        else:
            print("Invalid task number.")


# Delete task
def delete_task(tasks):

    view_tasks(tasks)

    if tasks:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):

            removed = tasks.pop(number-1)

            save_tasks(tasks)

            print(
                removed["name"],
                "deleted successfully!"
            )

        else:
            print("Invalid task number.")



# Main program
def main():

    tasks = load_tasks()

    while True:

        print("""
============================
 Student Task Manager
============================

1. View Tasks
2. Add Task
3. Complete Task
4. Delete Task
5. Exit
""")

        choice = input("Choose an option: ")


        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


main()
