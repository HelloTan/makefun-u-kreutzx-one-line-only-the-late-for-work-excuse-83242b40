#!/usr/bin/env python3
"""Late-for-work excuse entry for make.fun.

One line, said straight-faced at the office door: the excuse for being
late, kept inside the 1 to 120 character gate. The program writes exactly
that line to /output/entry.txt and nothing else.
"""

from pathlib import Path

EXCUSE = "Sorry I'm late - the self-checkout accused me of stealing my lunch and held me until security cleared my sandwich."
CAP = 120
DESTINATION = Path("/output/entry.txt")


def problems(text):
    found = []
    if not text.strip():
        found.append("blank")
    if any(ch in text for ch in "\r\n"):
        found.append("more than one line")
    if len(text) > CAP:
        found.append("too long: %d chars" % len(text))
    if not text.isascii():
        found.append("non-ASCII characters")
    return found


def run():
    bad = problems(EXCUSE)
    if bad:
        raise SystemExit("entry fails the gate: " + "; ".join(bad))
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)
    print("wrote %d characters to %s" % (len(EXCUSE), DESTINATION))


if __name__ == "__main__":
    run()
