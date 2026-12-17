---
name: quality-gates
description: Use before merging a task to the main branch and after pushing to main. Defines the two-phase hard gate (local: selected configuration + make check; CI: green on push) and how to interpret its result. References the Makefile, the CI workflow, and CONTRIBUTING.md for the exact commands.
---

# Quality Gates

The hard gate a task must pass. It has exactly two terminal states: **PASS**
or **BLOCKED**. There is no "pass with exceptions". The gate has two phases:
**local** (pre-merge) and **CI** (post-push to main). Both must pass.

The exact commands live in the `Makefile` and the CI workflow
(`.github/workflows/build.yaml`); file style in `CONTRIBUTING.md`; typography
rules in `docs/tex/` (via the `tex` skill). This skill defines only the gate
semantics — it does not restate those rules.

## Phase 1 — local (pre-merge)

The selected configuration (the `Makefile`/`usercfg.mk` defaults: xelatex +
biber). The full matrix (`make examples`) is **not** part of the gate — a
dissertation is not a template; it must build cleanly in the selected
configuration, not in every engine/backend combination. Never run `make
examples` as a gate step.

- **Per subtask** — `make <document>` for the affected document: zero errors,
  zero undefined references/citations.
- **Per task** (before merge) — `make` (all three documents) + clean log (no
  `Error`, no undefined reference/citation warnings) + `make check` (static
  integrity: character invariant, bibliography, `\todo`, indent idempotency).

Interpretation: all clean → proceed to merge (see the `git-workflow` skill).
Any failure → **BLOCKED**.

## Phase 2 — CI (post-push to main)

After the task is merged and pushed to main, the CI run must be **green**. The
CI workflow is the source of truth for what CI runs (`make` + `make check` in
a clean TeX Live 2025).

- Green CI → the task is fully complete.
- Red CI → **BLOCKED**. It must be fixed:
  - If caused by the just-pushed task → fix it within that task, before the
    task is considered done.
  - Otherwise → file a new issue and follow the normal task flow (no direct
    commits to main).

## On BLOCKED

- STOP. Do not merge. Do not mark the task done.
- Do **not** assess whether a failure is pre-existing or unrelated to your
  changes — fix it regardless.
- Do **not** leave an unresolved `\todo`, suppress a warning, or skip a check
  to make the build green (see the Blocked Work Protocol in the `subtask-loop`
  skill).
- A red CI run blocks task completion the same way a local failure does.
- Fix every failure and re-run until **PASS** (local) and green (CI).
