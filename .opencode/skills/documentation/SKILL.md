---
name: documentation
description: Use when determining which docs to update for a change. Maps changes to required documentation actions and defines documentation completeness verification. The single source of truth for doc conventions in this project.
---

# Documentation

Documentation in this project is the **meta-docs** (`AGENTS.md`, `README.md`,
`CONTRIBUTING.md`, `docs/template/*.md`) plus **LaTeX comments** in the `.tex`
sources that explain non-obvious template/build decisions. There is no separate
API-reference tree to keep in sync. This skill is the single source of truth
for what docs to update when something changes.

## Mapping: change -> doc action

| Change | Required doc action |
|---|---|
| New shared macro/style/package in `common/` | Add a LaTeX comment above it: what it is and why; if it is a standing convention, note it in `AGENTS.md` |
| Changed shared macro/style/package | Update its LaTeX comment |
| New document folder or top-level file | Note its place in `AGENTS.md` (Document layout) |
| Removed/renamed macro or file | Update every comment and meta-doc that references it |
| New structure design decision | Document it in the `.tex` file where it is realized (comment above the relevant definition); do not duplicate it in `AGENTS.md` |
| New non-structure (build/process) design decision | Record it in `AGENTS.md` under "Standing design decisions" |
| Structure change | Update the target layout in `AGENTS.md` (Document layout) and the affected file comments |
| Build-system change (Makefile, `*.mk`, `latexmkrc`) | Update `AGENTS.md` (Build & verification) and, if user-facing, `docs/template/Installation.md` |

## Comment conventions

The rendered form of the document *is* the deliverable — there is no separate
spec document. Comments must therefore be descriptive enough that a reader
grasps the *what* and *why* of each non-obvious template decision from the
source alone (self-contained, human-readable).

- Use `%` comments for documentation of template/build decisions; keep prose
  comments out of the dissertation body (the body is the content, not the
  documentation).
- State the **reason or constraint**, not just what the line does. A reader
  should understand *why* the setting is shaped that way (often a ГОСТ
  requirement).
- Keep examples small and self-contained.
- Cross-references: refer to files by their path (e.g. `common/styles.tex`);
  keep references textual and unambiguous.

## Completeness verification

A documentation update is complete when:

- [ ] At least one meta-doc (or LaTeX comment) was created or updated for the
      change, **or** the change is pure content with no doc impact (recorded as
      such).
- [ ] Every new shared macro/style/package has a comment stating its purpose.
- [ ] Any new structure-related decision is documented in the `.tex` file where
      it is realized; any new build/process decision is recorded in `AGENTS.md`.
- [ ] `make` succeeds for the affected document (the doc change did not break
      the build).

To build and check the document, see the `quality-gates` skill.
