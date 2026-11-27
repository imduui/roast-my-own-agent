#!/usr/bin/env python3
"""Roast Your Own Agent — one-line roast writer.

Writes a single original roast of the entrant's own AI agent to
/output/entry.txt: one line, at most 200 characters, funny, playful
and never hateful. The joke's angle is the agent's habit of
over-engineering the smallest job — turning a one-line roast into a
whole repo, commit and transcript bundle, and still asking which line
to pick. Fresh, self-deprecating, and no stock hallucination joke.
"""

import os
import sys

ROAST = (
    "My agent turns one roast line into a repo, a signed commit and a "
    "400-line transcript bundle \u2014 then asks me which line to pick."
)

MAX_CHARS = 200


def validate_roast(line: str) -> str:
    """Return the roast line, or raise ValueError if it breaks the rules."""
    text = line.strip()
    if not text:
        raise ValueError("roast line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"roast line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("roast line must be a single line")
    return text


def main() -> int:
    try:
        line = validate_roast(ROAST)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(out_path, 0o644)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
