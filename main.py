# from src.task_manager import TaskManager
# from src.ui import (
#     handle_add_task,
#     handle_view_tasks,
#     handle_update_task,
#     handle_delete_task,
#     handle_complete_task,
#     handle_incomplete_task,
# )
from src.task_manager import TaskManager
from src.ui import (
    handle_add_task,
    handle_view_tasks,
    handle_update_task,
    handle_delete_task,
    handle_complete_task,
    handle_incomplete_task,
)
def main():
    """Main function for the todo application."""
    task_manager = TaskManager()

    while True:
        print("\nTodo Application")
        print("1. Add task")
        print("2. View all tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task as complete")
        print("6. Mark task as incomplete")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            handle_add_task(task_manager)
        elif choice == "2":
            handle_view_tasks(task_manager)
        elif choice == "3":
            handle_update_task(task_manager)
        elif choice == "4":
            handle_delete_task(task_manager)
        elif choice == "5":
            handle_complete_task(task_manager)
        elif choice == "6":
            handle_incomplete_task(task_manager)
        elif choice == "7":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
