# AGENTS.md

This branch is a **working draft of a Russian doctoral dissertation**
(докторская диссертация, Doctor of Science degree),
built on the **Russian-Phd-LaTeX-Dissertation-Template**. The template supplies
the structure and build system (ГОСТ Р 7.0.11-2011, UTF-8, pdfTeX/XeTeX/LuaTeX,
BibTeX or BibLaTeX/Biber); the content — chapters, bibliography, and figures —
is the dissertation itself.

This file is an **entrypoint / TOC only** — details live in the docs linked
below.

## Start here

Before making changes, read:
- `README.md` — the thin entry point to the dissertation: what this
  repository is, where the content lives, and links to the working
  documents and the template documentation.
- `CONTRIBUTING.md` — how to contribute and the style rules.
- `docs/template/Installation.md` — building and compiling.
- `docs/template/Bibliography.md` — bibliography setup.

For task-driven work (multi-step changes tracked as GitHub issues), load the
`workflow-management` skill first — it drives the loop: plan → feature branch
→ subtasks → review → quality gate → merge.

## References

- **README.md** — the entry point to the dissertation: what this repository
  is, where the content lives, and links to the working documents and the
  template documentation.
- **CONTRIBUTING.md** — contribution workflow and code style.
- **docs/template/README.md** — the template's technical documentation:
  features, structure, build files, and license.
- **docs/dissertation/AUTHOR.md** — the entry point for everything about the
  dissertation author: publications, projects, and aggregator profiles.
- **docs/dissertation/REGULATORY_DOCS.md** — SPbU normative documents for the
  doctoral defense: links + analysis.
- **docs/dissertation/publications.md** — the verified publication list
  (working document).
- **docs/dissertation/META_ANALYSIS.md** — meta-analysis of domestic doctoral
  dissertations: benchmarks and the conceptual framework for the planned work
  (raw data and scripts live outside the repo, in
  `/mnt/storage/flpq_benchmarks/`).
- **docs/tex/README.md** — the project's TeX knowledge base (typography,
  source conventions); the `tex` skill is a thin pointer to it.
- **docs/template/Installation.md** — installation and command-line build.
- **docs/template/Bibliography.md** — bibliography formatting and
  troubleshooting.
- **docs/template/Links.md** — useful external links.
- **docs/template/Documents/** — the ГОСТ standards and regulations the
  template implements.

## Main Principles

* **Documentation is about "What" and "Why". The build system is about "How".**
* **This file is a short entry point for a fast, cold, error-free start.**
* **Only one source of truth. No duplicates.** Each fact — in the `.tex`
  sources, the Makefiles, and the docs — is stated exactly once. Use
  cross-references and links to avoid duplication. Find what you can to reuse
  before creating something new.
* **Adopt existing packages, don't reinvent them.** Before adding a new
  package or macro, check whether an existing LaTeX package (CTAN) or a macro
  already in `common/` does the job. Only roll your own if nothing fits, and
  record the decision.
* **Source-of-truth hierarchy: the `.tex` sources and the Makefiles > docs.**
  If a fact can be extracted from the sources or the build files, it is not
  duplicated in docs. Docs hold only what cannot be unambiguously reconstructed
  from code: design decisions, non-trivial constraints, and the rationale
  behind ГОСТ choices.
* **A document that compiles is the unit of verification.** A document that
  builds cleanly under `latexmk` (with the chosen engine and bibliography
  backend) is verified. There is no separate "test run" — the successful
  compilation *is* the test. Warnings in the `*.log` are acceptable; errors
  are not.
* **Match the scope of verification to the change.** Editing dissertation
  content needs a clean build of the affected document in the selected
  configuration; the full matrix (`make examples`) is not part of the gate
  (a dissertation is not a template). Gate semantics: the `quality-gates`
  skill.
* **Tools, not instructions.** If an existing tool does the job, run the tool.
  The build is driven by `make`; do not hand-run `latexmk`/`xelatex` when a
  `make` target exists.
* **Always learn, never forget** — encode patterns before the session ends.
* **Issues, pull requests, and their comments are a knowledge base.** Log
  task-related findings in the descriptions or comments of the respective
  issues/PRs. When facing a problem, first check whether a similar problem was
  already solved or described.

## Document layout

Three top-level documents, each with a matching folder:

- `dissertation.tex` → `Dissertation/` — the dissertation (main work). The
  actual content lives in `Dissertation/introduction.tex`,
  `Dissertation/part1.tex` … `part8.tex`, `Dissertation/conclusion.tex`, plus
  `acronyms.tex`, `dictionary.tex`, `references.tex`, `lists.tex`.
- `synopsis.tex` → `Synopsis/` — the synopsis (автореферат).
- `presentation.tex` → `Presentation/` — the defense presentation.

`docs/dissertation/AUTHOR.md` is an index of the dissertation author's
resources (publications, projects, aggregator profiles) — the entry point
for author-related lookups. It navigates to `biblio/author.bib` and
`common/data.tex` as the sources of truth and does not duplicate them.

Documentation lives in the `docs/` tree: `docs/template/` — the template's
technical documentation; `docs/dissertation/` — the working documents about
the dissertation being developed.

Shared material lives in:
- `common/` — settings, packages, styles, and content shared by the
  dissertation and synopsis (`data.tex`, `concl.tex`, `characteristic.tex`,
  `packages.tex`, `styles.tex`, `setup.tex`, `fonts.tex`, `newnames.tex`,
  `renames.tex`).
- `biblio/` — bibliography sources (`author.bib`, `registered.bib`,
  `external.bib`).
- `images/`, `listings/` — shared figures and code listings.

Shared content (the conclusion, the work's characteristic, metadata) is defined
once in `common/` and reused by both the dissertation and the synopsis — do not
duplicate it.

### Standing design decisions

Record decisions here as they are made, so they survive the session that made
them. Format: a short title, the decision, and the *why*.

- **Modern TeX Live (2025).** The build is developed and verified against a
  modern TeX Live (2025); CI runs the same. The default engine is `xelatex`
  (`BACKEND=-pdfxe`) with Liberation fonts (`FONTFAMILY=2`).
- **The build is the verification.** A document that compiles cleanly under
  `make` (no errors, no undefined references) is verified; there is no
  separate test run.
- **Layering.** `common/` is the shared base; `Dissertation/`, `Synopsis/`, and
  `Presentation/` depend on `common/`, never the reverse, and do not depend on
  each other.
- **Documentation layout.** `docs/template/` — the template's technical
  documentation (README, Installation, Bibliography, github, Links,
  Documents/); `docs/dissertation/` — the working documents about the
  dissertation being developed (AUTHOR.md, publications.md,
  REGULATORY_DOCS.md, META_ANALYSIS.md); `docs/tex/` — knowledge about
  working with TeX in this project (typography, source conventions; entry:
  `docs/tex/README.md`); the `tex` skill is a thin pointer to it; the root
  `README.md` — the thin entry point to the dissertation. The split mirrors
  the code layering; the upstream template keeps these files at the repo
  root, so future upstream syncs may conflict on the moved files — the fork
  layout wins.
- **Publication `#n` refs in GitHub issue bodies.** Backslash escaping
  (`\#n`) suppresses autolinks only in file rendering (GFM/cmark); in
  issue/PR bodies and comments GitHub's issue-reference autolinker ignores
  it (in a fork it resolves to the parent repo's issue). Use inline code
  (`` `#n` ``) for publication numbers in issue bodies and comments;
  genuine issue references (`issue #5`) stay unescaped.

## Build & verification

The build is driven by `make` (see `Makefile`, `unix.mk`/`windows.mk`,
`usercfg.mk`, `latexmkrc`). Key targets:

- `make` — build everything (synopsis, dissertation, presentation).
- `make dissertation` / `make synopsis` / `make presentation` — build one.
- `make draft` — fast draft-mode build.
- `make examples` — build the full matrix of engines × bibliography backends
  (descriptive target; not part of the gate — see the `quality-gates` skill).
- `make tikz TIKZFILE=<path>` — compile a single TikZ figure.
- `make indent` — format `.tex` sources with `latexindent` (config in
  `indent.yaml`).
- `make compress-lowdpi` / `make compress-cmyk` — post-process PDFs.
- `make clean` / `make distclean` — remove generated files.

Engine and options are selected via Makefile variables (`BACKEND`, `DRAFTON`,
`USEBIBER`, `FONTFAMILY`, `ALTFONT`, …); edit `usercfg.mk` for persistent
overrides. The build is developed and verified against a **modern TeX Live
(2025)**; CI (`.github/workflows/build.yaml`) runs `make` on the same version.

## Skills

### Workflow / process

| Skill | When to use |
|---|---|
| `.opencode/skills/workflow-management` | Driving the overall task loop (load first) |
| `.opencode/skills/planning` | Global plans, atomic subtasks, task authoring |
| `.opencode/skills/subtask-loop` | Executing one atomic subtask |
| `.opencode/skills/git-workflow` | Branching, commits, merging |
| `.opencode/skills/reusing` | Finding existing content/packages to reuse, not duplicate |
| `.opencode/skills/user-guidance-transfer` | Recording user guidance in the task record |
| `.opencode/skills/documentation` | Mapping changes to doc updates |
| `.opencode/skills/quality-gates` | The pre-merge gate that must pass |
| `.opencode/skills/code-review` | Whole-repo review before merge |

### Domain

| Skill | When to use |
|---|---|
| `.opencode/skills/tex` | Writing/editing `.tex` content; TeX questions — thin pointer to `docs/tex/` |

The first domain skill (`tex`) is in place; more (building, formatting,
bibliography) will be added under `.opencode/skills/` and linked here as they
land.

## Code style

From `CONTRIBUTING.md`:
- 4-space indentation (per `indent.yaml`).
- No trailing whitespace; a blank line at the end of each file.
- `LF` line endings (not `CRLF`); UTF-8 encoding.
