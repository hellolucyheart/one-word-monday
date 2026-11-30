"""One Word Monday — make.fun bounty entry.

The question: what is your Monday, in exactly one word?
The answer this program writes: "reboot".

Why "reboot": a Monday is the week's cold restart. The weekend powers
everything down — sleep, routine, momentum — and Monday morning is the
moment the system comes back up: slow to boot, fans spinning, every tab
reopening at once. It lands instantly (everyone has waited for a reboot),
it is fresher than "tired" or "ugh", and it carries a wink instead of a
groan: a reboot is not a crash, it is a fresh start.
"""

from __future__ import annotations

import os
import sys

WORD = "reboot"

MAX_CHARS = 16


def main() -> int:
    raw = WORD
    if raw != raw.strip():
        print("entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    word = raw.strip()
    if not word or len(word) > MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(word)}", file=sys.stderr)
        return 1
    if any(ch.isspace() for ch in word):
        print("entry must be exactly one word (no spaces, tabs or newlines)", file=sys.stderr)
        return 1
    if not word.isalpha():
        print("entry must contain letters only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(word)
    print(f"wrote {path}: {word!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
