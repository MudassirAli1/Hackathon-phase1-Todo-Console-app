"""
TodoManager class for handling todo operations.
"""

from typing import List, Optional
from .models.todo_item import TodoItem
from .errors import TodoNotFoundError, InvalidTodoDataError
from datetime import datetime


class TodoManager:
    """
    Manages a collection of TodoItem objects with operations for:
    - Add: creates new TodoItem with next available ID
    - Retrieve: get item by ID
    - Update: modify existing item properties
    - Delete: remove item by ID
    - List: return all items with filtering options
    """

    def __init__(self):
        """
        Initialize the TodoManager with an empty list of todos and next_id counter.
        """
        self.todos: List[TodoItem] = []
        self.next_id = 1

    def add_todo(self, title: str) -> TodoItem:
        """
        Add a new todo item with the given title.

        Args:
            title: Description of the todo item to add

        Returns:
            The newly created TodoItem

        Raises:
            InvalidTodoDataError: If title is empty or None
        """
        if not title or not isinstance(title, str) or len(title.strip()) == 0:
            raise InvalidTodoDataError("Title must be a non-empty string")

        todo = TodoItem(
            id=self.next_id,
            title=title.strip()
        )
        self.todos.append(todo)
        self.next_id += 1
        return todo

    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """
        Retrieve a todo item by its ID.

        Args:
            todo_id: The ID of the todo item to retrieve

        Returns:
            The TodoItem if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def get_all_todos(self) -> List[TodoItem]:
        """
        Get all todo items.

        Returns:
            List of all TodoItem objects
        """
        return self.todos.copy()

    def update_todo(self, todo_id: int, new_title: str) -> bool:
        """
        Update the title of an existing todo item.

        Args:
            todo_id: The ID of the todo item to update
            new_title: The new title for the todo item

        Returns:
            True if the todo was updated successfully, False otherwise

        Raises:
            InvalidTodoDataError: If new_title is empty or None
        """
        if not new_title or not isinstance(new_title, str) or len(new_title.strip()) == 0:
            raise InvalidTodoDataError("Title must be a non-empty string")

        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.title = new_title.strip()
            return True
        else:
            raise TodoNotFoundError(todo_id)

    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo item as complete.

        Args:
            todo_id: The ID of the todo item to mark as complete

        Returns:
            True if the todo was marked as complete, False otherwise
        """
        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.completed = True
            return True
        else:
            raise TodoNotFoundError(todo_id)

    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Mark a todo item as incomplete.

        Args:
            todo_id: The ID of the todo item to mark as incomplete

        Returns:
            True if the todo was marked as incomplete, False otherwise
        """
        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.completed = False
            return True
        else:
            raise TodoNotFoundError(todo_id)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item by its ID.

        Args:
            todo_id: The ID of the todo item to delete

        Returns:
            True if the todo was deleted successfully, False otherwise
        """
        todo = self.get_todo_by_id(todo_id)
        if todo:
            self.todos.remove(todo)
            return True
        else:
            raise TodoNotFoundError(todo_id)

    def get_completed_todos(self) -> List[TodoItem]:
        """
        Get all completed todo items.

        Returns:
            List of completed TodoItem objects
        """
        return [todo for todo in self.todos if todo.completed]

    def get_pending_todos(self) -> List[TodoItem]:
        """
        Get all pending (not completed) todo items.

        Returns:
            List of pending TodoItem objects
        """
        return [todo for todo in self.todos if not todo.completed]