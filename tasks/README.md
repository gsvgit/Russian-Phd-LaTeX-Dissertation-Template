# Tasks

Working plans for the task-driven workflow (see `AGENTS.md`, Skills).

- `global_plan.md` — the high-level plan across a **set** of tasks: task IDs,
  dependencies, conflicts, shared infrastructure, and execution order. Created
  when the user requests multiple tasks at once (see the `planning` skill).
- `detailed_plan.md` — the atomic-subtask breakdown of the **current** task:
  each subtask with its Code / Tests / Docs / Spec sections, marked `[done]`
  (with commit hash) or `[blocked]` as it progresses. This file is the single
  source of truth; it is mirrored onto the task issue's plan comment by
  `scripts/sync_plan_comment.py`.

These files are created per task and reflect the in-flight work; they are not
part of the dissertation content.
