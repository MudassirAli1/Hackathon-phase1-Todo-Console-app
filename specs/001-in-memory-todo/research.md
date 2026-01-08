# Research: In-Memory Python CLI Todo Application

**Date**: 2026-01-08
**Feature**: In-Memory Python CLI Todo Application
**Branch**: 001-in-memory-todo

## Research Summary

This research document addresses design decisions and technical considerations for implementing the CLI todo application according to the provided specifications and constitutional constraints.

## Decision Log

### 1. Data Structure for In-Memory Storage
- **Decision**: Use a list of dictionaries to store todo items in memory
- **Rationale**: Simple, efficient, and aligns with the in-memory constraint. Dictionaries provide easy access to todo properties (id, title, completed)
- **Alternative considered**: Class-based approach with TodoItem objects stored in a list - rejected as it adds unnecessary complexity for this simple application

### 2. CLI Interface Approach
- **Decision**: Implement a menu-driven CLI with numbered options and command-line arguments
- **Rationale**: Provides clear user interaction while satisfying the CLI-only constraint. Menu system offers guided experience, command-line arguments offer power-user functionality
- **Alternative considered**: Pure command-line arguments only - rejected as it would be less user-friendly for casual users

### 3. Unique ID Assignment
- **Decision**: Use auto-incrementing integer IDs starting from 1
- **Rationale**: Simple to implement, easy to understand for users, and satisfies the requirement for unique sequential IDs
- **Alternative considered**: Random numeric IDs - rejected as sequential IDs are more intuitive for users

### 4. Error Handling Strategy
- **Decision**: Implement graceful error handling with user-friendly messages for invalid inputs
- **Rationale**: Ensures application stability and provides good user experience when invalid commands or IDs are entered
- **Alternative considered**: Let Python exceptions bubble up - rejected as it would provide poor user experience

### 5. Input Validation
- **Decision**: Validate all user inputs and provide clear feedback
- **Rationale**: Prevents application crashes and guides users toward correct usage
- **Alternative considered**: Minimal validation - rejected as it would lead to unpredictable behavior

## Technology Best Practices

### Python Standard Library Usage
- Use `input()` for user interaction
- Use `sys.argv` for command-line argument parsing
- Use `datetime` module for timestamp functionality
- Use basic data structures (lists, dictionaries) for in-memory storage

### Code Organization
- Separate CLI interface from business logic
- Use functions with single responsibilities
- Implement proper exception handling
- Follow PEP 8 style guidelines

## Architecture Patterns

### Separation of Concerns
- `main.py`: Handles CLI interface and user interaction
- `todo_manager.py`: Contains business logic for todo operations
- `todo_item.py`: Defines the data structure for todo items

This pattern ensures clean code with clear function boundaries as required by the constitution.