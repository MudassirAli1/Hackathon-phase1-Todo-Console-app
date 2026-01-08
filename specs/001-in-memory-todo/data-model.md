# Data Model: In-Memory Python CLI Todo Application

**Date**: 2026-01-08
**Feature**: In-Memory Python CLI Todo Application
**Branch**: 001-in-memory-todo

## Entity Definitions

### TodoItem
Represents a single todo item with properties:

- **id**: integer, unique identifier assigned sequentially starting from 1
- **title**: string, the description of the todo item (required, non-empty)
- **completed**: boolean, indicates whether the todo item is completed (default: False)
- **created_at**: datetime, timestamp when the item was created

**Validation Rules**:
- id must be a positive integer
- title must be a non-empty string with length ≥ 1
- completed must be a boolean value
- created_at must be a valid datetime object

**State Transitions**:
- Initially: completed = False
- On "complete" command: completed = True
- On "incomplete" command: completed = False

### TodoList
Represents the collection of TodoItem objects:

- **items**: list of TodoItem objects, maintains order of insertion
- **next_id**: integer, tracks the next available ID for new items (starts at 1)

**Operations**:
- Add: creates new TodoItem with next available ID
- Retrieve: get item by ID
- Update: modify existing item properties
- Delete: remove item by ID
- List: return all items with filtering options

## Data Relationships

- TodoList contains multiple TodoItem instances
- Each TodoItem has a unique ID within the TodoList
- No cross-references between TodoItem instances

## Storage Model

**In-Memory Storage**:
- Data stored in runtime memory only (Python list/dict)
- No file persistence
- Data lost when application exits
- Thread-safe access not required (single-threaded CLI app)

## Access Patterns

1. **Sequential ID assignment**: New items receive the next available ID
2. **Direct ID lookup**: Items accessed by unique ID
3. **Full list retrieval**: All items displayed with status
4. **Batch operations**: Filter items by completion status

## Constraints

- **Integrity**: Each TodoItem must have a unique ID
- **Validation**: Title cannot be empty
- **Lifecycle**: Items exist only during application runtime
- **Concurrency**: Single-user access (no concurrent modifications)