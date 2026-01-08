"""
Main application entry point for the CLI Todo Application.
"""

import sys
from typing import List
from .todo_manager import TodoManager
from .errors import TodoNotFoundError, InvalidTodoDataError


def display_menu():
    """Display the main menu options to the user."""
    print("\nTodo Application")
    print("==============")
    print("1. Add Todo")
    print("2. View Todos")
    print("3. Update Todo")
    print("4. Delete Todo")
    print("5. Mark Complete")
    print("6. Mark Incomplete")
    print("7. Exit")
    print()


def get_user_choice() -> str:
    """
    Get and validate user's menu choice.

    Returns:
        The user's choice as a string
    """
    try:
        choice = input("Choose an option: ").strip()
        return choice
    except (EOFError, KeyboardInterrupt):
        print("\nExiting...")
        sys.exit(0)


def add_todo(todo_manager: TodoManager):
    """Handle adding a new todo item."""
    try:
        description = input("Enter todo description: ").strip()
        if not description:
            print("Error: Description cannot be empty")
            return

        todo = todo_manager.add_todo(description)
        print(f"Todo added with ID: {todo.id}")
    except InvalidTodoDataError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def view_todos(todo_manager: TodoManager):
    """Handle viewing all todo items."""
    try:
        todos = todo_manager.get_all_todos()
        if not todos:
            print("No todos found")
            return

        print("Todos:")
        for todo in todos:
            print(todo)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def update_todo(todo_manager: TodoManager):
    """Handle updating a todo item's description."""
    try:
        todo_id_input = input("Enter todo ID to update: ").strip()
        if not todo_id_input:
            print("Error: Todo ID cannot be empty")
            return

        todo_id = int(todo_id_input)
        new_description = input("Enter new description: ").strip()

        if not new_description:
            print("Error: Description cannot be empty")
            return

        todo_manager.update_todo(todo_id, new_description)
        print(f"Todo {todo_id} updated successfully")
    except ValueError:
        print("Error: Invalid ID format")
    except TodoNotFoundError:
        print(f"Error: Todo with ID {todo_id} not found")
    except InvalidTodoDataError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def delete_todo(todo_manager: TodoManager):
    """Handle deleting a todo item."""
    try:
        todo_id_input = input("Enter todo ID to delete: ").strip()
        if not todo_id_input:
            print("Error: Todo ID cannot be empty")
            return

        todo_id = int(todo_id_input)
        todo_manager.delete_todo(todo_id)
        print(f"Todo {todo_id} deleted successfully")
    except ValueError:
        print("Error: Invalid ID format")
    except TodoNotFoundError:
        print(f"Error: Todo with ID {todo_id} not found")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def mark_complete(todo_manager: TodoManager):
    """Handle marking a todo item as complete."""
    try:
        todo_id_input = input("Enter todo ID to mark complete: ").strip()
        if not todo_id_input:
            print("Error: Todo ID cannot be empty")
            return

        todo_id = int(todo_id_input)
        todo_manager.complete_todo(todo_id)
        print(f"Todo {todo_id} marked as complete")
    except ValueError:
        print("Error: Invalid ID format")
    except TodoNotFoundError:
        print(f"Error: Todo with ID {todo_id} not found")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def mark_incomplete(todo_manager: TodoManager):
    """Handle marking a todo item as incomplete."""
    try:
        todo_id_input = input("Enter todo ID to mark incomplete: ").strip()
        if not todo_id_input:
            print("Error: Todo ID cannot be empty")
            return

        todo_id = int(todo_id_input)
        todo_manager.mark_incomplete(todo_id)
        print(f"Todo {todo_id} marked as incomplete")
    except ValueError:
        print("Error: Invalid ID format")
    except TodoNotFoundError:
        print(f"Error: Todo with ID {todo_id} not found")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def handle_command_line_args(todo_manager: TodoManager, args: List[str]):
    """
    Handle command-line arguments for non-interactive usage.

    Args:
        todo_manager: The TodoManager instance to use
        args: Command-line arguments (excluding script name)
    """
    if not args:
        return False

    command = args[0].lower()

    if command == "add" and len(args) >= 2:
        try:
            description = " ".join(args[1:]).strip()
            if not description:
                print("Error: Description cannot be empty")
                return True

            todo = todo_manager.add_todo(description)
            print(f"Todo added with ID: {todo.id}")
        except InvalidTodoDataError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    elif command == "view":
        try:
            todos = todo_manager.get_all_todos()
            if not todos:
                print("No todos found")
            else:
                print("Todos:")
                for todo in todos:
                    print(todo)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    elif command == "complete" and len(args) >= 2:
        try:
            todo_id = int(args[1])
            todo_manager.complete_todo(todo_id)
            print(f"Todo {todo_id} marked as complete")
        except ValueError:
            print("Error: Invalid ID format")
        except TodoNotFoundError:
            print(f"Error: Todo with ID {todo_id} not found")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    elif command == "incomplete" and len(args) >= 2:
        try:
            todo_id = int(args[1])
            todo_manager.mark_incomplete(todo_id)
            print(f"Todo {todo_id} marked as incomplete")
        except ValueError:
            print("Error: Invalid ID format")
        except TodoNotFoundError:
            print(f"Error: Todo with ID {todo_id} not found")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    elif command == "update" and len(args) >= 3:
        try:
            todo_id = int(args[1])
            new_description = " ".join(args[2:]).strip()
            if not new_description:
                print("Error: Description cannot be empty")
                return True

            todo_manager.update_todo(todo_id, new_description)
            print(f"Todo {todo_id} updated successfully")
        except ValueError:
            print("Error: Invalid ID format")
        except TodoNotFoundError:
            print(f"Error: Todo with ID {todo_id} not found")
        except InvalidTodoDataError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    elif command == "delete" and len(args) >= 2:
        try:
            todo_id = int(args[1])
            todo_manager.delete_todo(todo_id)
            print(f"Todo {todo_id} deleted successfully")
        except ValueError:
            print("Error: Invalid ID format")
        except TodoNotFoundError:
            print(f"Error: Todo with ID {todo_id} not found")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    elif command == "help":
        print("Available commands:")
        print("  add <description>     - Add a new todo")
        print("  view                  - View all todos")
        print("  complete <id>         - Mark todo as complete")
        print("  incomplete <id>       - Mark todo as incomplete")
        print("  update <id> <desc>    - Update todo description")
        print("  delete <id>           - Delete a todo")
        print("  help                  - Show this help message")

    else:
        print("Error: Invalid command. Use 'help' for available commands.")

    return True


def main():
    """Main application loop."""
    todo_manager = TodoManager()

    # Check if command-line arguments are provided
    if len(sys.argv) > 1:
        handle_command_line_args(todo_manager, sys.argv[1:])
        return

    # Interactive menu mode
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == "1":
            add_todo(todo_manager)
        elif choice == "2":
            view_todos(todo_manager)
        elif choice == "3":
            update_todo(todo_manager)
        elif choice == "4":
            delete_todo(todo_manager)
        elif choice == "5":
            mark_complete(todo_manager)
        elif choice == "6":
            mark_incomplete(todo_manager)
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Error: Invalid command. Please try again.")

    print("Goodbye!")


if __name__ == "__main__":
    main()