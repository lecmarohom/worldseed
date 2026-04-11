#!/usr/bin/env python3
"""
Bard pipeline metadata checker.

Usage:
  bard-check.py emdash <file>        Count and list em dash positions in prose
  bard-check.py wordcount <file>     Count prose words (excluding frontmatter and callouts)
  bard-check.py frontmatter <file>   Check required frontmatter fields are present
  bard-check.py meta <json-file>     Pretty-print critique metadata JSON
  bard-check.py all <file>           Run emdash + wordcount + frontmatter together
"""

import json
import re
import sys
from pathlib import Path


REQUIRED_FRONTMATTER = ["date", "description", "tags", "stage", "source_session"]


def strip_frontmatter(text: str) -> tuple[str, str]:
    """Return (frontmatter_block, prose_body). frontmatter_block is empty string if absent."""
    if not text.startswith("---"):
        return "", text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return "", text
    return parts[1], parts[2]


def strip_callouts(text: str) -> str:
    """Remove Obsidian callout blocks (> [!type] lines)."""
    lines = []
    in_callout = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("> [!"):
            in_callout = True
        elif in_callout and stripped.startswith(">"):
            pass  # skip callout continuation
        else:
            in_callout = False
            lines.append(line)
    return "\n".join(lines)


def count_words(prose: str) -> int:
    clean = strip_callouts(prose)
    # Remove markdown syntax: headers, wikilinks, inline code, bold/italic markers
    clean = re.sub(r"#{1,6}\s", "", clean)
    clean = re.sub(r"\[\[.*?\]\]", "LINK", clean)
    clean = re.sub(r"`[^`]*`", "", clean)
    clean = re.sub(r"[*_]{1,3}", "", clean)
    clean = re.sub(r"---+", "", clean)
    return len(clean.split())


def cmd_emdash(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    _, prose = strip_frontmatter(text)
    lines = prose.splitlines()

    hits = []
    for i, line in enumerate(lines, start=1):
        count = line.count("\u2014")
        if count:
            hits.append((i, count, line.strip()))

    total = sum(c for _, c, _ in hits)
    if total == 0:
        print("OK: 0 em dashes found.")
        return 0

    print(f"FOUND: {total} em dash(es) across {len(hits)} line(s):")
    for lineno, count, content in hits:
        preview = content[:120] + ("..." if len(content) > 120 else "")
        print(f"  Line {lineno} ({count}x): {preview}")
    return 1


def cmd_wordcount(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    _, prose = strip_frontmatter(text)
    words = count_words(prose)
    print(f"WORDCOUNT: {words} words (prose only, frontmatter excluded)")
    return 0


def cmd_frontmatter(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    fm, _ = strip_frontmatter(text)
    if not fm:
        print("MISSING: No frontmatter block found.")
        return 1

    missing = []
    for field in REQUIRED_FRONTMATTER:
        pattern = re.compile(rf"^{re.escape(field)}\s*:", re.MULTILINE)
        if not pattern.search(fm):
            missing.append(field)

    if missing:
        print(f"MISSING FIELDS: {', '.join(missing)}")
        return 1

    print(f"OK: All required fields present ({', '.join(REQUIRED_FRONTMATTER)})")
    return 0


def cmd_meta(path: Path) -> int:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON — {e}")
        return 1

    chapter = data.get("chapter", "unknown")
    score = data.get("pass_score", "?")
    iterations = data.get("total_iterations", "?")
    weakest = data.get("weakest_criterion", "?")
    strongest = data.get("strongest_criterion", "?")
    history = data.get("score_history", [])
    criteria = data.get("criteria_scores", {})
    flags = data.get("sub_analysis_flags", {})

    print(f"Chapter:    {chapter}")
    print(f"Score:      {score} / 10  (passed on iteration {iterations})")
    print(f"History:    {' -> '.join(str(s) for s in history)}")
    print(f"Weakest:    {weakest}")
    print(f"Strongest:  {strongest}")
    print()
    print("Criteria scores:")
    for k, v in criteria.items():
        print(f"  {k:<28} {v}")
    print()
    print("Sub-analysis flags:")
    for k, v in flags.items():
        print(f"  {k:<28} {v}")

    summary = data.get("improvement_summary", "")
    if summary:
        print()
        print("Summary:")
        for line in summary.splitlines():
            print(f"  {line}")

    return 0


def cmd_all(path: Path) -> int:
    rc = 0
    print("=== FRONTMATTER ===")
    rc |= cmd_frontmatter(path)
    print()
    print("=== WORD COUNT ===")
    rc |= cmd_wordcount(path)
    print()
    print("=== EM DASHES ===")
    rc |= cmd_emdash(path)
    return rc


COMMANDS = {
    "emdash": cmd_emdash,
    "wordcount": cmd_wordcount,
    "frontmatter": cmd_frontmatter,
    "meta": cmd_meta,
    "all": cmd_all,
}


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    command = sys.argv[1].lower()
    file_arg = sys.argv[2]

    if command not in COMMANDS:
        print(f"Unknown command: {command}")
        print(f"Available: {', '.join(COMMANDS)}")
        sys.exit(1)

    path = Path(file_arg)
    if not path.exists():
        print(f"File not found: {file_arg}")
        sys.exit(1)

    rc = COMMANDS[command](path)
    sys.exit(rc)


if __name__ == "__main__":
    main()
