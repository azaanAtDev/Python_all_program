import sys

tasks = []  # global list to store tasks

# --- Functions ---
def display_tasks():
    """Display all tasks in the list"""
    if not tasks:
        print("\nNo tasks found.\n")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print()


def add_task(task):
    """Add a new task"""
    tasks.append(task)
    print(f"Task '{task}' added!\n")


def remove_task():
    """Remove a task by number (interactive)"""
    display_tasks()
    if not tasks:
        return
    try:
        task_num = int(input("Enter the task number to remove: "))
        removed = tasks.pop(task_num - 1)
        print(f"Task '{removed}' removed!\n")
    except (ValueError, IndexError):
        print("Invalid task number!\n")


# --- Main Function ---
def main():
    args = sys.argv

    # Command-line mode
    if len(args) > 1:
        command = args[1]

        if command == "add":
            if len(args) < 3:
                print("Error: Please provide a task to add.")
            else:
                task = " ".join(args[2:])
                add_task(task)

        elif command == "list":
            display_tasks()

        else:
            print("Unknown command. Use 'add' or 'list'.")
        return  # Exit after command-line execution

    # Interactive mode
    while True:
        print("==== To-Do List Menu ====")
        print("1. Display Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            display_tasks()
        elif choice == "2":
            task = input("Enter a new task: ").strip()
            add_task(task)
        elif choice == "3":
            remove_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1–4.\n")


if _name_ == "_main_":
    main()