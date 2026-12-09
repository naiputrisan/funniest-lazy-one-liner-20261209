#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — a make.fun program/v1 entry.

Writes one lazy one-liner to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable). The joke is assembled
from fragments at run time, then checked against the competition gate:
UTF-8 text, 1 to 200 characters, exactly one line.
"""

import os
import sys


def build_line() -> str:
    """Assemble the one-liner from its setup and its payoff.

    The split sits on the purchase: the setup buys the desk, the payoff
    buys the chair that defeats it. Every word pulls toward the flip —
    a standing desk, bought to stand at, undone by a taller chair so
    its owner can keep sitting. That is the whole joke, in one breath.
    """
    setup = "I bought a standing desk, then bought a taller chair"
    payoff = "so I could keep sitting at it."
    line = " ".join([setup, payoff])
    return line.strip()


def pick_output_path() -> str:
    """Prefer the grader's /output, fall back to a local ./output."""
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".write-probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    raise SystemExit("no writable output directory found")


def main() -> int:
    line = build_line()
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            "entry is %d characters, the gate allows 1-200" % len(line)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")

    path = pick_output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print("wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
