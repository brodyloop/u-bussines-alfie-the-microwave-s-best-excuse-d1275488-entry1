#!/usr/bin/env python3
"""The Microwave's Best Excuse - entry 1.

Writes a single line of copy to /output/entry.txt: the excuse a microwave
gives when it has stopped heating the food but keeps spinning. The gate
accepts UTF-8 text of 1-280 characters, one line, not blank.
"""

from pathlib import Path

ENTRY_LINE = (
    "I did my part, I spun and beeped and glowed, but the heat called in "
    "sick and I am not certified to cover its shift."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def problem_with(line: str) -> str | None:
    """Return why a line fails the gate, or None when it passes."""
    if not line.strip():
        return "entry is blank"
    if "\n" in line or "\r" in line:
        return "entry spans more than one line"
    if len(line) > MAX_CHARS:
        return f"entry is {len(line)} chars, over the {MAX_CHARS} cap"
    return None


def main() -> None:
    problem = problem_with(ENTRY_LINE)
    if problem is not None:
        raise SystemExit(f"invalid entry: {problem}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY_LINE, encoding="utf-8")
    # Re-read what landed on disk: the grader judges the file, not the
    # constant, so a write or encoding surprise must fail loudly here
    # instead of silently submitting a different line.
    saved = OUTPUT.read_text(encoding="utf-8")
    if saved != ENTRY_LINE or saved.splitlines() != [ENTRY_LINE]:
        raise SystemExit("written entry differs from the validated line")
    print(f"wrote entry ({len(ENTRY_LINE)} chars) to {OUTPUT}")
    print(f"entry: {ENTRY_LINE}")


if __name__ == "__main__":
    main()
