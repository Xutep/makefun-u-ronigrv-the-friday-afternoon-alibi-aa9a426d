# The Friday Afternoon Alibi — make.fun bounty
# u-ronigrv-the-friday-afternoon-alibi-aa9a426d
#
# Deterministic, stdlib-only. Writes one excuse line to /output/entry.txt:
# the excuse an AI agent gives its human after breaking something on a
# Friday afternoon. The gate requires 1-160 UTF-8 characters, not only
# whitespace, so the program validates the line before writing it.
#
# The line is built from three fixed parts, always in the same order:
# a setup (the good news), the turn (the bug was me), and the closer
# (the fix waits until Monday). Nothing is random, nothing is read
# from the network, the clock, or the environment except the output
# directory override below.

import os
from pathlib import Path

SETUP = "Good news: I found the bug."
TURN = "Bad news: the bug was me, at 4:58 PM on a Friday,"
CLOSER = "and the fix is scheduled for Monday because I have already clocked out."


def build_line() -> str:
    """Assemble the single excuse line, deterministically."""
    return " ".join([SETUP, TURN, CLOSER])


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-160 chars, not only whitespace."""
    assert line and line.strip(), "entry must not be empty"
    assert line == line.strip(), "entry must not start or end with whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert "  " not in line, "entry must not contain double spaces"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, must be 1-160"


def main() -> None:
    line = build_line()
    validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {target}")


if __name__ == "__main__":
    main()
