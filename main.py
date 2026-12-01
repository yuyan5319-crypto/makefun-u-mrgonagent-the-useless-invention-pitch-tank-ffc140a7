#!/usr/bin/env python3
"""The Useless Invention Pitch Tank.

Writes a single one-line pitch for a completely useless everyday
invention to /output/entry.txt, for make.fun's "The Useless Invention
Pitch Tank" competition. The pitch is fixed and deterministic: the
grader runs the program twice and both runs must produce the same
valid text, so there is no randomness, no network access and no input
besides this file.
"""

import os
import sys

# The pitch. One line, 185 characters, plain UTF-8, no trailing
# newline: the gate counts the text, so we write exactly the pitch
# and nothing else.
#
# Why this line: it names its own made-up object (ForgetfulVault), gives
# it a plain everyday job (keeping passwords safe) that it manages to
# do worse than nothing, and follows the absurdity through to a
# deadpan payoff ("technically, perfect security") delivered straight
# to the investors in the room.
PITCH = (
    "Investors, meet ForgetfulVault: it changes all your passwords "
    "every hour, then forgets the new ones \u2014 hackers can\u2019t get "
    "in, and neither can you, which is, technically, perfect security."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200
ENCODING = "utf-8"


def main() -> int:
    if not 1 <= len(PITCH) <= MAX_CHARS:
        print(
            f"pitch is {len(PITCH)} characters, outside the 1-{MAX_CHARS} range",
            file=sys.stderr,
        )
        return 1
    if "\n" in PITCH:
        print("pitch must be a single line", file=sys.stderr)
        return 1
    if not PITCH.strip():
        print("pitch is only whitespace", file=sys.stderr)
        return 1
    # The judge reads the pitch as one finished sentence, so it must
    # end with a sentence-ending mark.
    if PITCH[-1] not in ".!?":
        print("pitch must end with a sentence-ending mark", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(OUTPUT_PATH))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding=ENCODING) as f:
        f.write(PITCH)

    print(f"wrote {len(PITCH)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
