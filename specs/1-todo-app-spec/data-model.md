# Data Model: Task

## Entity: Task

Represents a single to-do item.

### Fields

| Field       | Type    | Description                      | Constraints                  | Default |
|-------------|---------|----------------------------------|------------------------------|---------|
| `id`        | integer | Unique identifier for the task   | Must be a positive integer   | (auto-incrementing) |
| `title`     | string  | The title of the task            | Max 200 characters, required |         |
| `description`| string  | A description of the task        | Max 1000 characters, optional| ""      |
| `completed` | boolean | The completion status of the task|                              | False   |

### State Transitions

- A `Task` is created with `completed` set to `False`.
- The `completed` field can be changed to `True` by the "complete" operation.
- The `completed` field can be changed to `False` by the "incomplete" operation.
