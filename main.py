#!/usr/bin/env python3
"""Best Excuse Wins (make.fun).

Writes one killer line -- the funniest excuse for missing a deadline --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line, 122 characters, one sentence:

    I finished at 11:58, but my laptop chose 11:59 to update itself
    and spent an hour apologizing in a language I don't speak.

Python 3.13, standard library only, no network, no input read.
"""

import os

LINE = (
    "I finished at 11:58, but my laptop chose 11:59 to update itself "
    "and spent an hour apologizing in a language I don't speak."
)


def validate_line(text: str) -> str:
    """Enforce the competition gate: 1-140 chars, one line, non-blank,
    one finished sentence. Raises ValueError on any violation so the
    program fails loudly instead of writing an invalid entry."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, must be 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one finished sentence")
    return text


def main() -> None:
    text = validate_line(LINE.strip())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, target)
    # The grader reads outputs as another user: make the final file
    # world-readable regardless of the process umask.
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    print(f"wrote {len(text)} chars to {target}")


if __name__ == "__main__":
    main()
