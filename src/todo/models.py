"""Todo data model."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Todo:
    """Represents a single todo item."""

    id: int
    title: str
    description: str
    created_at: datetime

    def __str__(self) -> str:
        """Return a formatted string representation of the todo."""
        lines = [
            f"ID: {self.id}",
            f"Title: {self.title}",
        ]
        if self.description:
            lines.append(f"Description: {self.description}")
        lines.append(f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        return "\n".join(lines)
