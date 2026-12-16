---
name: code-review
description: Use after all subtasks are committed and before merging a task to the main branch. Perform a whole-repo review of the task's changes, iterate to zero findings.
---

# Code Review

Run after all subtasks are committed, before the quality gate and merge. Review
the entire repo's diff for the task and iterate until there are zero findings.

`MAIN` — the main (integration) branch; its name is defined in the
«Branching model» section of `CONTRIBUTING.md`.

## Procedure

1. Determine the task's changes: `git diff --stat MAIN...HEAD` and
   `git diff MAIN...HEAD`.
2. Review against the checklist below.
3. For every finding, fix it in a follow-up commit on the same feature branch
   (one commit per subtask/fix as per `git-workflow`).
4. Repeat until zero findings.

## Checklist

- [ ] **Correctness** — every clause of the task issue (#N) is traceable to
      committed content. No unresolved `\todo`, no undefined references.
- [ ] **Consistency** — new content matches the conventions of the surrounding
      chapters and the ГОСТ requirements; terminology and notation are uniform.
- [ ] **Cross-references** — every `\ref`/`\cref`/`\autoref` resolves; figure,
      table, and equation numbering is correct and unbroken.
- [ ] **Bibliography** — every citation key exists in `biblio/`; no duplicate
      entries; the reference list is complete and correctly formatted.
- [ ] **Docs** — meta-docs updated per the `documentation` skill; each new
      shared macro/style states its purpose.
- [ ] **Duplication** — no copy-pasted or near-identical figures/macros/entries
      (see `reusing`).
- [ ] **Layering** — dependency direction in `AGENTS.md` (Document layout)
      respected (document folders depend on `common/`, never the reverse; no
      cross-dependency between the three document folders).
- [ ] **Style** — `CONTRIBUTING.md` style rules clean (indent, trailing
      whitespace, trailing newline, LF, UTF-8); naming consistent with the
      codebase.
- [ ] **Dead content** — no unused packages, macros, or commented-out blocks
      left behind.
- [ ] **Scope** — changes touch only what the task requires; no unrelated edits.

Zero findings means all boxes pass. Do not merge with known findings.
