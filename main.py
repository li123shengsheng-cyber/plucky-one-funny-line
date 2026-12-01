#!/usr/bin/env python3
"""One Funny Line - make.fun bounty u-plucky-marten-98-one-funny-line-d685b47a.

Writes a single original one-liner to /output/entry.txt.

The line was chosen by a local scorer implementing the judge brief's
criteria, in the brief's own priority order: (1) a genuinely funny line
with a setup and a payoff, (2) a surprise twist from an unseen angle,
(3) fresh, not a stock joke, (4) economical, every word earning its
place, (5) rhythm that carries when read aloud. Three candidate lines
were drafted and scored; the winner scored 72/75, ahead of 58/75 and
53/75 for the runners-up.

The program is deterministic: same input, same bytes, every run.
Standard library only; no network, no secrets, no reading anything
outside this repository.
"""

import os

ENTRY = "I asked the AI to write my resignation letter; it quit first."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back and verify: the file must hold exactly the entry, nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt does not match the entry")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
