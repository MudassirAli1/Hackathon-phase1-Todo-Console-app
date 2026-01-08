---
description: "Task list for In-Memory Python CLI Todo Application implementation"
---

# Tasks: In-Memory Python CLI Todo Application

**Input**: Design documents from `/specs/001-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `todo_app/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in todo_app/
- [x] T002 [P] Create models directory in todo_app/models/
- [x] T003 [P] Create tests directory in tests/

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 [P] Create TodoItem model in todo_app/models/todo_item.py
- [x] T005 [P] Create TodoManager class in todo_app/todo_manager.py
- [x] T006 Create main application entry point in todo_app/main.py
- [x] T007 Create basic error handling infrastructure in todo_app/errors.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add New Todo Items (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their list via the command-line interface with unique sequential IDs

**Independent Test**: The user can successfully add a new todo item to the list and verify it appears in subsequent views of the todo list

### Implementation for User Story 1

- [x] T008 [P] [US1] Implement TodoItem constructor with id, title, completed, created_at in todo_app/models/todo_item.py
- [x] T009 [US1] Implement TodoManager.add_todo() method in todo_app/todo_manager.py
- [x] T010 [US1] Implement command-line argument parsing for add command in todo_app/main.py
- [x] T011 [US1] Implement CLI menu option for adding todos in todo_app/main.py
- [x] T012 [US1] Add validation for empty descriptions in todo_app/todo_manager.py
- [x] T013 [US1] Implement sequential ID assignment in todo_app/todo_manager.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View and Manage Todo Items (Priority: P2)

**Goal**: Enable users to view their current todo list, mark items as complete, and delete items they no longer need

**Independent Test**: The user can view the complete todo list, mark items as complete/incomplete, and remove items from the list

### Implementation for User Story 2

- [x] T014 [P] [US2] Implement TodoManager.get_all_todos() method in todo_app/todo_manager.py
- [x] T015 [P] [US2] Implement TodoManager.complete_todo() method in todo_app/todo_manager.py
- [x] T016 [P] [US2] Implement TodoManager.delete_todo() method in todo_app/todo_manager.py
- [x] T017 [US2] Implement CLI menu option for viewing todos in todo_app/main.py
- [x] T018 [US2] Implement CLI menu option for marking todos complete in todo_app/main.py
- [x] T019 [US2] Implement CLI menu option for deleting todos in todo_app/main.py
- [x] T020 [US2] Implement formatted display of todos with ID, status, and description in todo_app/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Update Existing Todo Items (Priority: P3)

**Goal**: Allow users to modify the description of an existing todo item to reflect changes in requirements or details

**Independent Test**: The user can update the description of an existing todo item and verify the change persists in subsequent operations

### Implementation for User Story 3

- [x] T021 [US3] Implement TodoManager.update_todo() method in todo_app/todo_manager.py
- [x] T022 [US3] Implement CLI menu option for updating todo descriptions in todo_app/main.py
- [x] T023 [US3] Implement validation for empty descriptions in update operation in todo_app/todo_manager.py
- [x] T024 [US3] Implement error handling for invalid todo IDs in todo_app/todo_manager.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Additional Features and Error Handling

**Goal**: Implement remaining features and robust error handling as specified in contracts

### Implementation for Additional Features

- [x] T025 Implement mark incomplete functionality in todo_app/todo_manager.py
- [x] T026 Implement CLI menu option for marking todos incomplete in todo_app/main.py
- [x] T027 [P] Implement error handling for invalid commands in todo_app/main.py
- [x] T028 [P] Implement error handling for invalid IDs in todo_app/todo_manager.py
- [x] T029 [P] Implement error handling for invalid command formats in todo_app/main.py
- [x] T030 Implement graceful exit functionality in todo_app/main.py

**Checkpoint**: All core features are implemented and error handling is robust

---
## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 [P] Add comprehensive error messages per contract specifications in todo_app/main.py
- [x] T032 [P] Add input validation for all commands per contract specifications in todo_app/todo_manager.py
- [x] T033 [P] Add command-line argument support alongside menu interface in todo_app/main.py
- [x] T034 [P] Add help documentation to CLI interface in todo_app/main.py
- [x] T035 [P] Add proper exit message in todo_app/main.py
- [x] T036 Run quickstart.md validation to ensure all features work as expected

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Additional Features (Phase 6)**: Depends on User Story 1-3 completion
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI implementation
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement TodoItem constructor with id, title, completed, created_at in todo_app/models/todo_item.py"
Task: "Implement TodoManager.add_todo() method in todo_app/todo_manager.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence