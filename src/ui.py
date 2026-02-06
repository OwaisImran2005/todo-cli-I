from src.task_manager import TaskManager

def handle_add_task(task_manager: TaskManager):
    """Handles adding a new task."""
    title = input("Enter task title: ")
    description = input("Enter task description (optional): ")
    task = task_manager.add_task(title, description)
    print(f"Task '{task.title}' added with ID {task.id}.")

def handle_view_tasks(task_manager: TaskManager):
    """Handles viewing all tasks."""
    tasks = task_manager.get_all_tasks()
    if not tasks:
        print("No tasks found.")
        return

    print("{:<5} {:<20} {:<40} {}".format("ID", "Title", "Description", "Completed"))
    print("-" * 80)
    for task in tasks:
        status = "Yes" if task.completed else "No"
        print("{:<5} {:<20} {:<40} {}".format(task.id, task.title, task.description, status))

def handle_update_task(task_manager: TaskManager):
    """Handles updating a task."""
    try:
        task_id = int(input("Enter task ID to update: "))
        title = input("Enter new title: ")
        description = input("Enter new description: ")
        task = task_manager.update_task(task_id, title, description)
        if task:
            print(f"Task {task_id} updated.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a valid integer for the task ID.")

def handle_delete_task(task_manager: TaskManager):
    """Handles deleting a task."""
    try:
        task_id = int(input("Enter task ID to delete: "))
        task = task_manager.get_task(task_id)
        if task:
            confirm = input(f"Are you sure you want to delete task {task_id}? (yes/no): ")
            if confirm.lower() == "yes":
                if task_manager.delete_task(task_id):
                    print(f"Task {task_id} deleted.")
                else:
                    print(f"Task with ID {task_id} not found.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a valid integer for the task ID.")

def handle_complete_task(task_manager: TaskManager):
    """Handles marking a task as complete."""
    try:
        task_id = int(input("Enter task ID to mark as complete: "))
        task = task_manager.mark_task_complete(task_id)
        if task:
            print(f"Task {task_id} marked as complete.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a valid integer for the task ID.")

def handle_incomplete_task(task_manager: TaskManager):
    """Handles marking a task as incomplete."""
    try:
        task_id = int(input("Enter task ID to mark as incomplete: "))
        task = task_manager.mark_task_incomplete(task_id)
        if task:
            print(f"Task {task_id} marked as incomplete.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a valid integer for the task ID.")
