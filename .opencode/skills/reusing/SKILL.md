---
name: reusing
description: Use before creating any new content, macros, figures, or documentation. Run this reuse checklist to find existing material to reuse or generalize instead of duplicating — including existing LaTeX packages (the CTAN ecosystem). Enforces the "one source of truth / no duplicates" principle.
---

# Reusing

Before writing new content or docs, search for existing material and reuse or
generalize it. Duplicating an existing macro, figure, bibliography entry, or
doc section violates the project's single-source-of-truth principle.

## Checklist

Run through these before creating new material:

- [ ] **Existing content** — search `Dissertation/`, `Synopsis/`, and
      `Presentation/` for an existing section, figure, table, or listing that
      already does (or nearly does) the job. Prefer generalizing the existing
      one over adding a near-copy.
- [ ] **Common layer** — check `common/` for a macro, style, package, or shared
      setting to reuse rather than re-declare in a document folder.
- [ ] **Shared documents** — check `common/characteristic.tex`,
      `common/concl.tex`, and `common/data.tex` for content that is already
      shared between the dissertation and the synopsis before re-writing it.
- [ ] **Bibliography** — check `biblio/` (`author.bib`, `registered.bib`,
      `external.bib`) for an existing entry before adding a duplicate.
- [ ] **Figures / listings** — check `images/` and `listings/` for an existing
      asset to reuse rather than re-import.
- [ ] **Meta-docs** — check `AGENTS.md`, `README.md`, `CONTRIBUTING.md`, and
      `docs/template/` for a section to update rather than add a new page.
- [ ] **External packages** — before defining a new macro or importing a new
      package, check whether an existing LaTeX package provides it (see
      "External packages" below).

## External packages

The checklist extends to the ecosystem: before defining foundational material,
prefer an existing LaTeX package over a local re-implementation (the "adopt
existing packages" principle in `AGENTS.md`).

- **Search:** start with the packages already loaded in `common/packages.tex`
  and `common/styles.tex`, then CTAN (the canonical registry for LaTeX
  packages), then the TeX Stack Exchange and the LaTeX community.
- **Evaluate:** compatibility with the pinned toolchain (modern TeX Live 2025 —
  check the package's CTAN status and the CI package list in
  `.github/workflows/build.yaml`); maintenance status; license compatibility
  (the project is CC BY 4.0); fit (does it provide the macros/abstractions the
  document needs?); weight (dependency size, build time — heavy packages slow
  the build).
- **Adopt:** add it to `common/packages.tex` (or the document's
  `*packages.tex`); `\usepackage` it in the consuming document. External
  packages sit below all project layers (like the base), so the layering rule
  is preserved.
- **Record:** a non-trivial adoption (large/central package) is a design
  decision — record it in `AGENTS.md` under "Standing design decisions" (per
  the `documentation` skill's mapping). If nothing fits, roll your own
  minimally and record why existing packages didn't fit (subtask plan / commit
  message).

## Rules

- If a close match exists, **generalize it** (make it flexible enough to cover
  both cases) rather than copy-paste.
- Respect the layering in `AGENTS.md` (Document layout): reuse flows downward
  (a document folder reuses `common/`), never upward.
- Record what is reused in each subtask's **Code** section of
  `tasks/detailed_plan.md`.
- When in doubt, prefer the existing abstraction; only create new material when
  no reasonable generalization is possible.
