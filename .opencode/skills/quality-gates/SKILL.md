---
name: quality-gates
description: Use before merging a task to the main branch. Defines the hard gate that must pass (clean build + clean log) and how to interpret its result. References CONTRIBUTING.md and the CI workflow for the exact commands.
---

# Quality Gates

The hard gate a task must pass before merging. It has exactly two terminal
states: **PASS** or **BLOCKED**. There is no "pass with exceptions".

## What the gate is

The gate is the combination of the build and the clean-log check. The exact
commands live in `CONTRIBUTING.md` and the CI workflow; this skill defines only
the gate semantics.

- **Build** — `make <document>` (or `make` for all). The affected document must
  build with **zero** errors and **zero** undefined references/citations. This
  is the core check: a document that compiles is verified.
- **Clean-log check** — the final `*.log` must contain no `Error` and no
  "undefined" reference/citation warnings. Optionally, a clean rebuild
  (`make distclean` then `make`) to rule out stale auxiliary files.

The CI workflow (`.github/workflows/build.yaml`) is the source of truth for what
the gate runs in CI; this skill only defines the gate semantics.

## Procedure

1. Run `make <document>`. It must succeed with zero errors and zero undefined
   references.
2. Inspect the final `*.log` for `Error` and undefined reference/citation
   warnings. There must be none.
3. (Optional) Run a clean rebuild to rule out stale aux files.
4. Interpret the result:
   - All clean → **PASS**. Proceed to merge (see `git-workflow`).
   - Any failure → **BLOCKED**.

## On BLOCKED

- STOP. Do not merge. Do not mark the task done.
- Do **not** assess whether a failure is pre-existing or unrelated to your
  changes — fix it regardless.
- Do **not** leave an unresolved `\todo`, suppress a warning, or skip a check
  to make the build green (see the Blocked Work Protocol in the `subtask-loop`
  skill).
- Fix every failure and re-run until **PASS**.
