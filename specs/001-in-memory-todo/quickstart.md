# Quickstart Guide: In-Memory Python CLI Todo Application

**Date**: 2026-01-01-08
**Feature**: In-Memory Python CLI Todo Application
**Branch**: 001-in-memory-todo

## Overview

This guide provides instructions for running and using the CLI-based todo application with in-memory storage.

## Prerequisites

- Python 3.13+ installed
- Standard Python library (no external dependencies required)

## Setup Instructions

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is available in your environment

## Running the Application

```bash
cd todo_app
python main.py
```

Or alternatively:
```bash
python -m todo_app.main
```

## Basic Usage

Upon starting, the application presents a menu with the following options:

1. **Add Todo**: Creates a new todo item
   - Enter description when prompted
   - Item receives a unique ID automatically

2. **View Todos**: Displays all todo items
   - Shows ID, title, and completion status
   - Lists all items in chronological order

3. **Update Todo**: Modifies an existing todo item
   - Enter the ID of the item to update
   - Enter the new description

4. **Delete Todo**: Removes a todo item
   - Enter the ID of the item to delete

5. **Mark Complete**: Marks a todo as completed
   - Enter the ID of the item to mark complete

6. **Mark Incomplete**: Marks a completed todo as incomplete
   - Enter the ID of the item to mark incomplete

7. **Exit**: Quit the application
   - All data is cleared upon exit

## Command-Line Arguments (Alternative Usage)

Instead of the menu interface, you can use command-line arguments:

```bash
python main.py add "Buy groceries"
python main.py view
python main.py complete 1
python main.py update 1 "Buy organic groceries"
python main.py delete 1
```

## Example Workflow

```bash
$ python main.py
Todo Application
==============

1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Mark Incomplete
7. Exit

Choose an option: 1
Enter todo description: Buy milk
Todo added with ID: 1

Choose an option: 2
Todos:
[1] [ ] Buy milk

Choose an option: 5
Enter todo ID to mark complete: 1
Todo 1 marked as complete

Choose an option: 2
Todos:
[1] [x] Buy milk

Choose an option: 7
Exiting...
```

## Error Handling

- Invalid IDs will show an error message
- Empty descriptions are not allowed
- Invalid menu options will prompt for valid input
- Application will not crash on invalid input

## Limitations

- Data is stored in memory only and will be lost when the application exits
- Single-user application (no concurrency support)
- No file persistence