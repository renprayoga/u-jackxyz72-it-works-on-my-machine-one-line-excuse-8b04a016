#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes exactly one line (<=200 chars) to /output/entry.txt: the
confession after "it works on my machine". It names the exact three
things that differed (an undocumented .env, a timezone, an ancient
cache), the exact hour production broke, and who was watching.
No trailing newline: the gate counts every character.
"""

import os

LINE = (
    "It works on my machine: it has the undocumented March .env, my "
    "timezone, and a cache older than our intern. Production met "
    "the truth at 9:04 a.m., live, in front of the CEO."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
