#!/usr/bin/env python3
"""Write the competition artifact: one pitch line, <= 140 characters.

The line is held twice on purpose: PITCH is what gets written (so the
program needs nothing but itself), and entry.txt is the editable source
that must agree with it byte for byte.
"""

import os
import pathlib
import sys

# The pitch: title as verb, the control scheme as the hook, one botched
# order as the picture of play. 134 characters.
PITCH = (
    "Waggle: a beehive RTS you command only by dancing; botch one waggle "
    "and ten thousand bees fly five miles to a flower that isn't there."
)


def check(text):
    """Enforce the gate: UTF-8, 1 to 140 characters, not only whitespace."""
    if not text.strip():
        raise SystemExit("pitch is empty or only whitespace")
    if len(text) > 140:
        raise SystemExit("pitch is %d characters, over the 140 limit" % len(text))
    text.encode("utf-8")
    return text


def main():
    text = check(PITCH)

    source = pathlib.Path(__file__).resolve().parent / "entry.txt"
    if source.is_file():
        on_disk = source.read_text(encoding="utf-8")
        if on_disk != text:
            raise SystemExit("entry.txt disagrees with PITCH")

    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))

    print("wrote %s (%d characters)" % (target, len(text)), file=sys.stderr)


if __name__ == "__main__":
    main()
