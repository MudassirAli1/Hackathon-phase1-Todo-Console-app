# API Contracts: In-Memory Python CLI Todo Application

**Date**: 2026-01-08
**Feature**: In-Memory Python CLI Todo Application
**Branch**: 001-in-memory-todo

## Overview

This document defines the interface contracts for the CLI todo application. Since this is a command-line interface application, the contracts specify the command structure and expected behaviors.

## Command Interface Specifications

### 1. Add Todo Command
**Command Pattern**: `add <description>` or Menu Option 1

**Input**:
- description: string, required, non-empty

**Output**:
- Success: "Todo added with ID: [id]"
- Error: "Error: Description cannot be empty" or "Invalid command format"

**Behavior**:
- Creates a new TodoItem with the provided description
- Assigns the next available sequential ID
- Sets completed status to False by default
- Returns the assigned ID to the user

### 2. View Todos Command
**Command Pattern**: `view` or Menu Option 2

**Input**: None required

**Output**:
- Success: Formatted list showing all todos with ID, status, and description
- Format: `[ID] [status] description` where status is [ ] for incomplete, [x] for complete
- Error: "No todos found" if list is empty

**Behavior**:
- Displays all todos in chronological order
- Shows completion status for each item
- Handles empty list gracefully

### 3. Update Todo Command
**Command Pattern**: `update <id> <new_description>` or Menu Option 3

**Input**:
- id: integer, required, must exist in current list
- new_description: string, required, non-empty

**Output**:
- Success: "Todo [id] updated successfully"
- Error: "Error: Todo with ID [id] not found" or "Error: Description cannot be empty"

**Behavior**:
- Updates the description of the specified todo item
- Preserves all other properties (completion status, creation time)
- Validates that the ID exists before attempting update

### 4. Delete Todo Command
**Command Pattern**: `delete <id>` or Menu Option 4

**Input**:
- id: integer, required, must exist in current list

**Output**:
- Success: "Todo [id] deleted successfully"
- Error: "Error: Todo with ID [id] not found"

**Behavior**:
- Removes the specified todo item from the list
- Does not affect IDs of other items
- Adjusts internal tracking as needed

### 5. Mark Complete Command
**Command Pattern**: `complete <id>` or Menu Option 5

**Input**:
- id: integer, required, must exist in current list

**Output**:
- Success: "Todo [id] marked as complete"
- Error: "Error: Todo with ID [id] not found"

**Behavior**:
- Changes the completion status of the specified item to True
- Updates display status to reflect completion

### 6. Mark Incomplete Command
**Command Pattern**: `incomplete <id>` or Menu Option 6

**Input**:
- id: integer, required, must exist in current list

**Output**:
- Success: "Todo [id] marked as incomplete"
- Error: "Error: Todo with ID [id] not found"

**Behavior**:
- Changes the completion status of the specified item to False
- Updates display status to reflect incompleteness

### 7. Exit Command
**Command Pattern**: Menu Option 7

**Input**: None required

**Output**: "Exiting..."

**Behavior**:
- Terminates the application
- Clears all in-memory data
- Performs any necessary cleanup

## Error Contract

All commands must handle errors gracefully with clear, user-friendly messages:

- **Invalid ID**: "Error: Todo with ID [id] not found"
- **Empty Description**: "Error: Description cannot be empty"
- **Invalid Command**: "Error: Invalid command. Please try again."
- **General Error**: "An unexpected error occurred: [message]"

## Data Validation Contract

- All IDs must be positive integers
- All descriptions must be non-empty strings
- Commands must follow specified patterns
- Invalid inputs must not cause application crashes