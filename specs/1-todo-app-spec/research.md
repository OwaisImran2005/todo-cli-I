# Research: In-Memory Python Console Todo Application

## Task ID Generation

**Decision**: Task IDs will be sequential integers, starting from 1.
**Rationale**: This is the simplest approach and is sufficient for an in-memory application. It is also explicitly stated in the functional requirements of the specification.
**Alternatives considered**:
-   **UUIDs**: More complex than necessary for this application.
-   **Random numbers**: Could lead to collisions and adds unnecessary complexity.

## Data Storage

**Decision**: Tasks will be stored in a dictionary in memory. The keys will be the task IDs (integers) and the values will be the Task objects.
**Rationale**: A dictionary provides fast lookups by ID, which is a common operation (updating, deleting, completing tasks). It's a simple and efficient choice for in-memory storage.
**Alternatives considered**:
-   **List of Task objects**: This would require iterating through the list to find a task by ID, which is less efficient than a dictionary lookup.

## User Interface

**Decision**: The user interface will be a simple command-line interface (CLI) with a main loop that prompts the user for commands.
**Rationale**: This is a standard and straightforward approach for a console application. It is easy to implement and use.
**Alternatives considered**:
-   **ncurses-style interface**: More complex to implement and not required by the specification.
