#!/usr/bin/env python3
"""Write a three-word production outage alert with a parenthetical reason."""
import os
import re
from pathlib import Path

LINE = "Prod Is Asleep (we tucked it in with a Friday deploy and read it the error logs)"
MAX_CHARS = 140


def validate(line: str) -> None:
    assert line and "\n" not in line, "must be exactly one non-empty line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    match = re.fullmatch(r"(\S+) (\S+) (\S+) \((.+)\)", line)
    assert match, "form must be: Three Word Alert (reason)"
    assert len(match.groups()[:3]) == 3 and match.group(4).strip()
    # Alert words read like a pager title; the reason stays lowercase.
    assert all(word[:1].isupper() for word in match.groups()[:3])


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)}/{MAX_CHARS} chars: {LINE}")


if __name__ == "__main__":
    main()
