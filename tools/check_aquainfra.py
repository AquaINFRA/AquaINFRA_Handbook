#!/usr/bin/env python3
"""Check handbook pages against the rules that keep them readable on aquainfra.eu/training.

aquainfra.eu reads the Markdown in docs/ from the main branch and renders it with its
own styles. It does not load our CSS, JavaScript or layouts. See STYLEGUIDE.md,
section 12. Run from the repository root:

    python3 tools/check_aquainfra.py

Exit code 1 means at least one problem was found.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "docs"
SKIP = {"trainings/_TEMPLATE/Template_Guideline.md"}
LIQUID_OK = {"index.md", "06_use_cases.md"}  # aquainfra.eu replaces these pages with its own

# Classes aquainfra.eu styles, plus classes checked to read fine there without styling.
KNOWN_CLASSES = {
    # styled by aquainfra.eu
    "video-container", "video-wrapper", "table-wrapper", "callout", "callout--tip",
    "callout--important", "badge", "video-reference",
    "hero-section", "hero-title", "hero-subtitle", "homepage-section", "section-container",
    "learning-path", "path-step", "step-marker", "step-content", "step-title", "step-desc",
    "step-links", "step-link",
    # unstyled there, but the content still reads correctly
    "chapter-intro", "chapter-meta", "diagram", "diagram--svg", "diagram--svg--w620",
    "diagram--svg--w860", "figure-scroll", "figure-pair", "col-narrow", "fig-canvas",
    "fig-title", "fig-label", "fig-sub", "fig-note", "fig-accent-sky", "fig-accent-emerald",
    "fig-accent-amber", "fig-accent-rose", "fig-accent-lime", "fig-accent-violet",
    "fig-accent-ink", "flow-steps", "flow-step", "flow-step__title", "flow-step__body",
    "flow-step__note", "flow-step--emerald", "flow-step--rose", "flow-step--amber",
    "flow-step--sky", "flow-step--critical", "knowledge-check", "answer-content",
    "question-list", "mermaid",
}
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⭕]")


def blank_lines_inside(text, tag):
    """Line numbers of blank lines between <tag ...> and </tag>."""
    hits, depth = [], 0
    for no, line in enumerate(text.splitlines(), 1):
        if depth and not line.strip():
            hits.append(no)
        depth += len(re.findall(rf"<{tag}\b", line)) - len(re.findall(rf"</{tag}>", line))
    return hits


def check(path):
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    problems = []
    for no, line in enumerate(text.splitlines(), 1):
        if re.search(r'\sstyle="', line):
            problems.append((no, 'inline style="..." (aquainfra.eu keeps it; use a class)'))
        if "—" in line or "–" in line:
            problems.append((no, "em or en dash (use a hyphen, comma or colon)"))
        if EMOJI.search(line):
            problems.append((no, "emoji or icon glyph"))
        if re.search(r"work package 6|\bWP6\b", line, re.I):
            problems.append((no, 'do not use "Work Package 6" or "WP6"'))
        if "{%" in line and pathlib.PurePosixPath(rel).name not in LIQUID_OK:
            problems.append((no, "Liquid tag {% ... %} (aquainfra.eu does not run Liquid)"))
        for expr in re.findall(r"\{\{(.*?)\}\}", line):
            if expr.strip() != "relative_root" and pathlib.PurePosixPath(rel).name not in LIQUID_OK:
                problems.append((no, "Liquid output {{ %s }} (only {{ relative_root }} works there)" % expr.strip()))
        for cls in re.findall(r'class="([^"{}]+)"', line):
            for name in cls.split():
                if name not in KNOWN_CLASSES and pathlib.PurePosixPath(rel).name not in LIQUID_OK:
                    problems.append((no, f'class "{name}" is not on the aquainfra.eu list; check it there, then add it to KNOWN_CLASSES'))
    for tag in ("svg", "figure"):
        for no in blank_lines_inside(text, tag):
            problems.append((no, f"blank line inside <{tag}> (breaks the figure on aquainfra.eu)"))
    return [(rel, no, msg) for no, msg in sorted(problems)]


def main():
    found = []
    for path in sorted(ROOT.rglob("*.md")):
        if path.relative_to(ROOT).as_posix() in SKIP:
            continue
        found += check(path)
    for rel, no, msg in found:
        print(f"docs/{rel}:{no}: {msg}")
    print(f"{len(found)} problem(s) found." if found else "All pages pass the aquainfra.eu checks.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
