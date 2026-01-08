"""
TodoItem model representing a single todo item.
"""

from datetime import datetime
from typing import Dict, Any


class TodoItem:
    """
    Represents a single todo item with properties:
    - id: integer, unique identifier assigned sequentially starting from 1
    - title: string, the description of the todo item (required, non-empty)
    - completed: boolean, indicates whether the todo item is completed (default: False)
    - created_at: datetime, timestamp when the item was created
    """

    def __init__(self, id: int, title: str, completed: bool = False, created_at: datetime = None):
        """
        Initialize a TodoItem instance.

        Args:
            id: Unique identifier for the todo item
            title: Description of the todo item
            completed: Whether the todo item is completed (default: False)
            created_at: Timestamp when the item was created (default: current time)
        """
        if not isinstance(id, int) or id <= 0:
            raise ValueError("ID must be a positive integer")

        if not isinstance(title, str) or len(title.strip()) == 0:
            raise ValueError("Title must be a non-empty string")

        self.id = id
        self.title = title.strip()
        self.completed = completed
        self.created_at = created_at if created_at is not None else datetime.now()

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the TodoItem to a dictionary representation.

        Returns:
            Dictionary with all todo item properties
        """
        return {
            'id': self.id,
            'title': self.title,
            'completed': self.completed,
            'created_at': self.created_at.isoformat()
        }

    def __str__(self) -> str:
        """
        String representation of the TodoItem for display purposes.

        Returns:
            Formatted string showing the todo item status and title
        """
        status = 'x' if self.completed else ' '
        return f"[{self.id}] [{status}] {self.title}"

    def __repr__(self) -> str:
        """
        Developer representation of the TodoItem.

        Returns:
            Detailed string representation for debugging
        """
        return f"TodoItem(id={self.id}, title='{self.title}', completed={self.completed})"