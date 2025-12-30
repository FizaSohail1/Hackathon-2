"""In-memory todo repository for storing todos."""

from datetime import datetime
from typing import Optional

from todo.models import Todo


class TodoRepository:
    """Repository for managing todos in memory."""

    MAX_TITLE_LENGTH = 200
    MAX_DESCRIPTION_LENGTH = 1000

    def __init__(self) -> None:
        """Initialize an empty repository."""
        self._todos: list[Todo] = []
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> Todo:
        """Add a new todo to the repository.

        Args:
            title: The title of the todo (1-200 characters).
            description: Optional description (0-1000 characters).

        Returns:
            The created Todo instance.
        """
        if not title or len(title) > self.MAX_TITLE_LENGTH:
            raise ValueError(
                f"Title must be between 1 and {self.MAX_TITLE_LENGTH} characters."
            )
        if len(description) > self.MAX_DESCRIPTION_LENGTH:
            raise ValueError(
                f"Description must be {self.MAX_DESCRIPTION_LENGTH} characters or fewer."
            )

        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            created_at=datetime.now(),
        )
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def get_all(self) -> list[Todo]:
        """Return all todos in creation order.

        Returns:
            A list of all todos.
        """
        return list(self._todos)

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """Find a todo by its ID.

        Args:
            todo_id: The ID to search for.

        Returns:
            The Todo if found, None otherwise.
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def update(
        self, todo_id: int, title: Optional[str], description: Optional[str]
    ) -> Optional[Todo]:
        """Update an existing todo.

        Args:
            todo_id: The ID of the todo to update.
            title: New title (or None to keep current).
            description: New description (or None to keep current).

        Returns:
            The updated Todo if found, None otherwise.
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return None

        if title is not None:
            if not title or len(title) > self.MAX_TITLE_LENGTH:
                raise ValueError(
                    f"Title must be between 1 and {self.MAX_TITLE_LENGTH} characters."
                )
            todo.title = title

        if description is not None:
            if len(description) > self.MAX_DESCRIPTION_LENGTH:
                raise ValueError(
                    f"Description must be {self.MAX_DESCRIPTION_LENGTH} characters or fewer."
                )
            todo.description = description

        return todo

    def delete(self, todo_id: int) -> bool:
        """Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete.

        Returns:
            True if deleted, False if not found.
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                del self._todos[i]
                return True
        return False

    def count(self) -> int:
        """Return the number of todos in the repository.

        Returns:
            The count of todos.
        """
        return len(self._todos)
