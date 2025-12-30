"""Todo manager for business logic and operations."""

from typing import Optional

from todo.models import Todo
from todo.repository import TodoRepository


class TodoManager:
    """Manages todo operations with business logic."""

    def __init__(self) -> None:
        """Initialize the todo manager with a repository."""
        self._repository = TodoRepository()

    def add_todo(self, title: str, description: str = "") -> Todo:
        """Add a new todo.

        Args:
            title: The title of the todo.
            description: Optional description.

        Returns:
            The created Todo.
        """
        return self._repository.add(title, description)

    def get_all_todos(self) -> list[Todo]:
        """Get all todos.

        Returns:
            A list of all todos.
        """
        return self._repository.get_all()

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """Get a todo by its ID.

        Args:
            todo_id: The ID to search for.

        Returns:
            The Todo if found, None otherwise.
        """
        return self._repository.get_by_id(todo_id)

    def update_todo(
        self,
        todo_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Optional[Todo]:
        """Update a todo.

        Args:
            todo_id: The ID of the todo to update.
            title: New title (or None to keep current).
            description: New description (or None to keep current).

        Returns:
            The updated Todo if found, None otherwise.
        """
        return self._repository.update(todo_id, title, description)

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo.

        Args:
            todo_id: The ID of the todo to delete.

        Returns:
            True if deleted, False if not found.
        """
        return self._repository.delete(todo_id)

    def count(self) -> int:
        """Get the count of todos.

        Returns:
            The number of todos.
        """
        return self._repository.count()
