#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Character invariant checker for *.tex sources (static gate, no build).
#
# Rule (single source of truth: docs/tex/typography.md, «Инвариант символов»):
# .tex files contain only ASCII (U+0000-U+007F) and Cyrillic (U+0400-U+04FF);
# any other character must be written as a TeX command. The symbol->TeX
# mapping table lives in docs/tex/typography.md and is deliberately NOT
# duplicated here.
#
# Each violation is reported as: file:line:col: U+XXXX <repr>
# (1-based line and column). Exit 1 if any violation, 0 otherwise.
import os
import sys

# VCS dir + build output dir (the only build dir in .gitignore). All other
# *.tex files in the tree are tracked sources; no generated .tex artifacts
# exist (latexmk/biber emit .aux/.log/.bbl/etc., never .tex).
SKIP_DIRS = {".git", "latex.out"}


def is_violation(ch):
    cp = ord(ch)
    return cp >= 0x80 and not (0x0400 <= cp <= 0x04FF)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tex_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name.endswith(".tex"):
                tex_files.append(os.path.join(dirpath, name))
    tex_files.sort()

    violations = []
    for path in tex_files:
        try:
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
        except UnicodeDecodeError as e:
            print(f"{path}: not valid UTF-8 ({e})")
            violations.append((path, 0, 0, 0, ""))
            continue
        # split on \n only: exotic line separators (U+0085, U+2028) are
        # themselves violations and must stay inside their line
        for lineno, line in enumerate(text.split("\n"), start=1):
            for col, ch in enumerate(line, start=1):
                if is_violation(ch):
                    violations.append((path, lineno, col, ord(ch), ch))

    if violations:
        for path, lineno, col, cp, ch in violations:
            print(f"{path}:{lineno}:{col}: U+{cp:04X} {ch!r}")
        print(f"ERROR: {len(violations)} character invariant violation(s) "
              f"in .tex files.")
        print("See docs/tex/typography.md for the mapping.")
        sys.exit(1)
    print(f"OK: {len(tex_files)} .tex files checked, "
          f"character invariant holds.")


if __name__ == "__main__":
    main()
