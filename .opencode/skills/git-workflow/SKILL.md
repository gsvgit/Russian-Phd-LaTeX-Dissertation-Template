---
name: git-workflow
description: Use when doing git operations: committing, merging, rebasing. Covers the operational procedure (commit validation, merge to the main branch, pre-merge checks); the branching/commit model lives in CONTRIBUTING.md.
---

# Git Workflow

The model (branching scheme, commit message format, merge strategy, quality
gate) is documented in the "Contribution guidelines" section of
`CONTRIBUTING.md` (single source of truth). This skill keeps only the
operational procedure.

`MAIN` — the main (integration) branch; its name is defined in the
«Branching model» section of `CONTRIBUTING.md`.

## Commits

**Pre-commit validation**: before running `git commit`, verify the prepared
message follows the format from the docs — Conventional Commits with exactly
one subtask identifier (`feat(<task>-S<n>): ...`; ranges, lists, or commas are
forbidden). If the message mentions multiple subtask identifiers, STOP — split
the changes into individual commits. One commit per completed atomic subtask.

**Issue-closing validation**: every completed task carries the closing keyword
for its own issue (`Closes #<task>`) plus one per linked issue it fully resolves
(`Fixes #N` for defects, `Closes #N` otherwise) — all as standalone lines in
exactly one commit: the last subtask's commit. Verify on the feature branch:

```bash
git log MAIN..HEAD --format=%B | grep -cE '^(Fixes|Closes) #[0-9]+$'
```

must print `0` before the last subtask's commit and, afterwards, exactly one
line per fully resolved issue including the task's own (no more). A task that
only partially addresses a linked issue uses a bare `#N` reference (no
keyword). The model and closing timing live in the "Contribution guidelines"
section of `CONTRIBUTING.md`.

### Pre-commit checklist

1. Run the commit gate: the `CONTRIBUTING.md` style rules, `make` (build the
   affected document), and a clean-log check (no errors, no undefined
   references).

### Commit scope

- Each commit is a self-contained, compilable increment (`make` succeeds for
  the affected document).
- Commit messages must be detailed enough to understand why changes were
  required.

## Merging to the main branch

### Pre-merge checks

Run the quality gate (see the `quality-gates` skill). All checks MUST pass
before merging. **This is absolute — no exceptions, no self-assessment.**

### Merge strategy

Rebase the feature branch onto `MAIN`, then fast-forward `MAIN` to it. The
individual subtask commits are preserved and the history of `MAIN` stays
linear. Never squash: squashing destroys the per-subtask commit structure that
the commit message format is built around (each commit already carries its own
detailed message, so no combined merge message is needed).

```bash
git checkout MAIN
# only if MAIN has new commits since the branch was created:
git checkout feature/<task>-<desc> && git rebase MAIN && git checkout MAIN
git merge --ff-only feature/<task>-<desc>
git branch -d feature/<task>-<desc>
```

If `MAIN` has not moved, skip the rebase — the fast-forward alone is enough.
Delete the merged feature branch (safe delete only).

## Rules

- No emergency fixes.
- All work is local; `push` only happens when the user asks to publish.

## Publishing (push)

`push` only happens when the user asks to publish. After pushing to `MAIN`,
check the CI run: `gh run list --branch MAIN --limit 1` (or `gh run watch`).
The CI run must be green (the CI phase of the gate — see the `quality-gates`
skill); a red run blocks task completion.
