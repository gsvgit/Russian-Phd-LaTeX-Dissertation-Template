---
name: planning
description: Use when planning tasks: creating global plans across multiple tasks, decomposing a task into atomic subtasks, or authoring new task descriptions. Covers multi-task planning, detailed plan format, atomic subtask requirements, and task authoring guidelines.
---

# Planning

## Multi-task Planning

When the user asks to work on a **set of tasks** (several task IDs), do NOT jump
directly into implementation. First create a high-level global plan in
`tasks/global_plan.md`.

The global plan must:

- List all tasks to be done with their IDs and brief descriptions.
- Identify dependencies between tasks (which must be done before which).
- Identify potential conflicts or overlapping changes (e.g., two tasks
  modifying the same `.tex` file or the same `common/` setting).
- Identify shared infrastructure (macros, styles, bibliography entries,
  figures) that multiple tasks need. Create shared material in `common/` to
  avoid duplication across tasks.
- Identify existing reusable material (macros in `common/`, CTAN packages,
  existing figures/listings) that new tasks should use rather than reinvent.
- **Reuse analysis**: load the `reusing` skill and run the reuse checklist
  against existing content and documentation before creating new material.
- Align tasks with the target layout in `AGENTS.md` (Document layout).
- Propose an execution order that minimizes rework and avoids conflicts.

After the global plan is created, proceed with the normal working loop: one
task at a time, feature branch per task, detailed plan in
`tasks/detailed_plan.md` for each.

## Detailed Plan (Atomic Subtasks)

`tasks/detailed_plan.md` MUST decompose the task into atomic subtasks. Each
subtask:

- Is small enough to complete in a single focused work session (typically
  30–90 minutes).
- Produces a **compilable increment** — after it, `make` succeeds for the
  affected document and no undefined reference or unresolved `\todo` is left
  uncommitted.
- Has a unique identifier (e.g., "S1", "S2") used in commit messages and plan
  tracking.
- Has a **self-contained spec**: a fresh agent holding only the detailed plan
  and prior subtask reports must be able to execute it — no unstated
  assumptions from the planning session (subtasks are executed by fresh
  subagents; see the `subtask-loop` skill).

If a task is ambiguous or underspecified **during planning** (conflicting
requirements, unclear scope, missing constraints), do not guess. Ask the user
for clarification, then transfer the guidance to the task per the
`user-guidance-transfer` skill before proceeding with decomposition.

Before writing the detailed plan, load the `reusing` skill and run the reuse
checklist: search existing content and documentation for macros, bibliography
entries, and sections that can be reused or generalized. Record what is reused
in each subtask's **Code** section.

### Subtask Format

Each subtask in `tasks/detailed_plan.md` MUST include these four sections. **A
subtask with missing Code, Tests, or Docs sections is incomplete and must not
be executed.** For a dissertation, the sections mean:

- **Code** — the `.tex` files to create or modify, and the content, structure,
  figures, or bibliography entries to add.
- **Tests** — the build check: "`make <document>` builds cleanly with no
  undefined references"; or "none — pure prose, no new labels/references".
- **Docs** — meta-doc updates (`AGENTS.md`, `README.md`, `CONTRIBUTING.md`,
  `docs/template/`) if the change touches the template/build/shared conventions;
  otherwise "none — pure content".

```
### SN: <title>

**Code:** <.tex files to create or modify, content/figures/biblio to add>
**Tests:** <build check, e.g. "make dissertation builds cleanly"; or
           "none — pure prose">
**Docs:** <meta-docs to update, or "none — pure content">

**Spec:**
- <detailed specification of what to write or change>
```

Example:

```
### S1: Draft the introduction's problem statement

**Code:** `Dissertation/introduction.tex` — add the problem-statement
          paragraph with `\label{sec:intro:problem}`
**Tests:** `make dissertation` builds cleanly; no undefined references
**Docs:** none — pure content

**Spec:**
- State the research problem in 2–3 sentences, citing the motivating
  references from `biblio/external.bib` ...
```

### Documentation Mapping

For the mapping of changes to required doc actions, load the `documentation`
skill — it is the single source of truth. Use it when writing the **Docs**
section of each subtask.

### Granularity

If a subtask cannot be committed as a self-contained, compilable increment, it
is too large — split it further. The commit message format lives in the
"Contribution guidelines" section of `CONTRIBUTING.md`; the operational commit
procedure lives in the `git-workflow` skill.

### Bounded uncommitted work

Uncommitted work on a feature branch must never exceed one atomic subtask. If a
session is interrupted, the loss is bounded to that single subtask.

## Post-Implementation Design Notes

When a task hits a content or design limitation — partially completed, with
unresolved `\todo`s or remaining work — append a `## Design Notes` section to
`tasks/detailed_plan.md`. This serves as persistent design knowledge for future
task refinement. The section must be structured as follows:

```
## Design Notes (discovered during implementation)

### <Topic Title>

Design rationale, structure, conventions — as confirmed by the user.

### <Failure Topic Title>

- Root causes with concrete examples (e.g., "the cross-reference
  `\cref{fig:x}` is undefined because the figure was moved to an appendix")
- What was attempted and why it didn't fully work
- Remaining work: concrete, actionable items
- Unresolved items: list them and the reason
```

Requirements:

- Every limitation MUST be traceable to a concrete file, a concrete
  label/reference, and a concrete attempt.
- Never write vague descriptions like "some references are broken" — specify
  which reference, in which file, and what was tried.
- Remaining work items must be actionable (e.g., "add the missing
  `\label{fig:x}` to `Dissertation/part2.tex` and rebuild") — not vague goals.
- If the user provided design guidance (e.g., a structural choice, a
  convention), record it in the `### <Topic>` section as the authoritative
  reference, per the `user-guidance-transfer` skill.

## Task Authoring Guidelines

When creating a new task issue (`gh issue create`, label `task`), follow these
rules (they apply to the issue body):

- **Specify the statement upfront.** If the task introduces a section, figure,
  or bibliography entry, include the exact target (file, label, citation key)
  in the task description.
- **Keep tasks single-responsibility.** A task should do one thing. If it
  requires more than 5 sub-items or spans multiple unrelated concerns, split it
  into multiple tasks.
- **Specify consistency requirements.** For any content that must match another
  part (e.g., "the synopsis conclusion must mirror the dissertation
  conclusion"), state it explicitly so the shared material in `common/` is used
  from the start.
- **Specify scope.** If a change must apply to all three documents
  (dissertation, synopsis, presentation) or only one, state it explicitly.
- **Specify reuse expectations.** If the task builds on existing material
  (e.g., "reuse the macro from `common/styles.tex`"), name the dependencies.
  This prevents reinvention.

## Task Completeness Verification

See the `subtask-loop` skill — it is the single source of truth for verifying
task completion before a task is considered done.
