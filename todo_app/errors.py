"""
Custom error classes for the Todo Application.
"""


class TodoError(Exception):
    """Base exception class for todo-related errors."""
    pass


class TodoNotFoundError(TodoError):
    """Raised when a requested todo item is not found."""
    def __init__(self, todo_id: int):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found")


class InvalidTodoDataError(TodoError):
    """Raised when invalid data is provided for a todo item."""
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class DuplicateTodoError(TodoError):
    """Raised when attempting to create a duplicate todo item."""
    def __init__(self, todo_id: int):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} already exists")