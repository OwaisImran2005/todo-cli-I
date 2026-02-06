from typing import Dict, List
from src.models import Task

class TaskManager:
    """Manages a collection of tasks."""

    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Adds a new task."""
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task | None:
        """Gets a task by its ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Gets all tasks."""
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: str, description: str) -> Task | None:
        """Updates a task."""
        task = self.get_task(task_id)
        if task:
            task.title = title
            task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_task_complete(self, task_id: int) -> Task | None:
        """Marks a task as complete."""
        task = self.get_task(task_id)
        if task:
            task.completed = True
        return task

    def mark_task_incomplete(self, task_id: int) -> Task | None:
        """Marks a task as incomplete."""
        task = self.get_task(task_id)
        if task:
            task.completed = False
        return task
