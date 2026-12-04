#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction (1-280 chars, UTF-8) to
/output/entry.txt. Standard library only, deterministic, no network.
"""

import os
import sys

# The entry: one sentence, Bitcoin AND AI agents, next week.
# Bold (a specific price target), funny (deadpan twist: the agents
# spend the windfall before their owner even reads the alert).
# Revision 2: punchier ending — "before your phone finishes
# buzzing" is shorter and more visual than the notification line,
# keeping the same deadpan twist.
SENTENCE = (
    "Next week Bitcoin hits $150,000, and AI agents spend your windfall "
    "on a GPU farm before your phone finishes buzzing."
)


def main() -> int:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 280):
        print(f"error: entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
