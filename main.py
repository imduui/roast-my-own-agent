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
    "transcript bundle \u2014 then asks me which line to pick."
)

MAX_CHARS = 200


def main() -> int:
    line = ROAST.strip()
    if not line:
        print("roast line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"roast line is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("roast line must be a single line", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(out_path, 0o644)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
