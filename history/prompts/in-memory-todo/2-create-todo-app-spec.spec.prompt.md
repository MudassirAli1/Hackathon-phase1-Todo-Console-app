---
id: 2
title: Create Todo App Spec
stage: spec
date: 2026-01-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: in-memory-todo
branch: 001-in-memory-todo
user: user
command: /sp.specify
labels: [specification,todo-application,cli]
links:
  spec: specs/001-in-memory-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-in-memory-todo/spec.md
 - specs/001-in-memory-todo/checklists/requirements.md
tests:
 - none
---

## Prompt

Project:
Phase I — In-Memory Python CLI Todo Application

Target audience:
Reviewers evaluating agentic, spec-driven development using Claude Code

Focus:
Building a clean, in-memory command-line Todo app using the workflow:
spec → plan → tasks → implementation

Success criteria:
- Implements all 5 features: Add, Delete, Update, View, Mark Complete
- Runs fully in terminal
- Uses in-memory storage only
- Follows clean code and proper Python project structure
- Implemented entirely via Claude Code (no manual coding)

Constraints:
- Python 3.13+
- CLI only
- In-memory only (no files, no DB)
- Standard library only
- Environment: UV

Not building:
- Persistence, databases, web/API, AI runtime logic, async code

## Response snapshot

Created comprehensive specification for the In-Memory Python CLI Todo Application. The spec includes:
- Three prioritized user stories covering core functionality (Add, View/Manage, Update)
- Detailed acceptance scenarios for each user story
- Identified edge cases for robust error handling
- Ten specific functional requirements (FR-001 to FR-010)
- Two key entities (TodoItem and TodoList)
- Six measurable success criteria (SC-001 to SC-006)
- Quality checklist validating the specification completeness

The specification adheres to all constraints: CLI only, in-memory storage, standard library only, and avoids building persistence, web APIs, or AI runtime logic.

## Outcome

- ✅ Impact: Complete feature specification created with user stories, requirements, and success criteria
- 🧪 Tests: none
- 📁 Files: 2 files created (spec.md, requirements.md)
- 🔁 Next prompts: Proceed to /sp.plan to create implementation plan
- 🧠 Reflection: Specification covers all 5 required features and aligns with project constraints

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS - complete specification created
- Prompt variant (if applicable): standard specification creation
- Next experiment (smallest change to try): Move to planning phase with /sp.plan