#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny one-sentence excuse for a missed deadline.

The excuse is written fresh for this bounty: a laptop dies, the backup turns
out to live on the same laptop, and the deadline responds by filing for
divorce. Specific, sayable, and tight enough to land on a first reading.
"""

import os

EXCUSE = (
    "My laptop died mid-sentence, my backup was on the same laptop, "
    "and the deadline quietly filed for divorce."
)


def main() -> None:
    text = EXCUSE.strip()
    if not text or len(text) > 140:
        raise SystemExit("excuse must be 1-140 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
