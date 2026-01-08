# In-Memory Python CLI Todo Application

This is a command-line todo application with in-memory storage that supports all 5 core operations: Add, View, Update, Delete, and Mark Complete.

## Features

- **Add Todo**: Add new todo items with descriptions
- **View Todos**: Display all todo items with their status and IDs
- **Update Todo**: Modify the description of existing todo items
- **Delete Todo**: Remove todo items from the list
- **Mark Complete/Incomplete**: Change the completion status of todo items

## Usage

### Interactive Mode
Run the application interactively:
```bash
python -m todo_app.main
```

This will start the interactive menu where you can choose from options 1-7:
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Mark Incomplete
7. Exit

### Command Line Mode
You can also use the application with command-line arguments:

```bash
# Add a new todo
python -m todo_app.main add "Buy groceries"

# View all todos
python -m todo_app.main view

# Mark a todo as complete (ID 1)
python -m todo_app.main complete 1

# Mark a todo as incomplete (ID 1)
python -m todo_app.main incomplete 1

# Update a todo (ID 1 with new description)
python -m todo_app.main update 1 "Buy organic groceries"

# Delete a todo (ID 1)
python -m todo_app.main delete 1

# Show help
python -m todo_app.main help
```

## Architecture

- **todo_app/**: Main application package
  - `main.py`: Entry point with CLI and interactive menu
  - `todo_manager.py`: Business logic for todo operations
  - `models/todo_item.py`: Todo item data structure
  - `errors.py`: Custom exception classes

## Key Characteristics

- **In-Memory Storage**: All data is stored in runtime memory only and is lost when the application exits
- **Clean Code**: Clear separation of concerns with single responsibility principle
- **Error Handling**: Comprehensive error handling with user-friendly messages
- **Validation**: Input validation to prevent invalid data

## Running Tests

To run the validation tests:
```bash
python test_validation.py
```

### Run through
 ```bash
 python -m todo_app.main
```