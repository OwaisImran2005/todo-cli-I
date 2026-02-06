# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `specs/1-todo-app-spec/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create `src` directory
- [X] T002 Initialize Python project with UV in the root directory: `uv init`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [X] T003 Create `Task` class in `src/models.py` as defined in `data-model.md`.
- [X] T004 Create `TaskManager` class in `src/task_manager.py`. This class will manage the collection of tasks.

---

## Phase 3: User Story 1 - Add a Task (Priority: P1) 🎯 MVP

**Goal**: Allows users to add a new task.

**Independent Test**: User can add a task and see a success message.

### Implementation for User Story 1

- [X] T005 [US1] Implement `add_task(self, title: str, description: str)` method in the `TaskManager` class in `src/task_manager.py`.
- [X] T006 [US1] Implement the "add" command in `src/ui.py`. This will prompt the user for a title and description and call the `add_task` method.

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Allows users to view all tasks.

**Independent Test**: User can view a list of all tasks.

### Implementation for User Story 2

- [X] T007 [US2] Implement `get_all_tasks(self)` method in the `TaskManager` class in `src/task_manager.py`.
- [X] T008 [US2] Implement the "view" command in `src/ui.py`. This will display all tasks in a formatted table.

---

## Phase 5: User Story 3 - Update a Task (Priority: P3)

**Goal**: Allows users to update an existing task.

**Independent Test**: User can update a task's title and description.

### Implementation for User Story 3

- [X] T009 [US3] Implement `update_task(self, task_id: int, title: str, description: str)` method in the `TaskManager` class in `src/task_manager.py`.
- [X] T010 [US3] Implement the "update" command in `src/ui.py`.

---

## Phase 6: User Story 4 - Delete a Task (Priority: P3)

**Goal**: Allows users to delete a task.

**Independent Test**: User can delete a task.

### Implementation for User Story 4

- [X] T011 [US4] Implement `delete_task(self, task_id: int)` method in the `TaskManager` class in `src/task_manager.py`.
- [X] T012 [US4] Implement the "delete" command in `src/ui.py`. This should include a confirmation step.

---

## Phase 7: User Story 5 - Mark a Task as Complete/Incomplete (Priority: P2)

**Goal**: Allows users to change the completion status of a task.

**Independent Test**: User can mark a task as complete and then as incomplete.

### Implementation for User Story 5

- [X] T013 [US5] Implement `mark_task_complete(self, task_id: int)` method in the `TaskManager` class in `src/task_manager.py`.
- [X] T014 [US5] Implement `mark_task_incomplete(self, task_id: int)` method in the `TaskManager` class in `src/task_manager.py`.
- [X] T015 [US5] Implement the "complete" and "incomplete" commands in `src/ui.py`.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T016 Implement the main application loop in `src/main.py`. This will display the menu and handle user input.
- [X] T017 Add error handling for invalid input and non-existent task IDs to all relevant functions.
- [X] T018 Update `README.md` with final usage instructions and a description of the project.
