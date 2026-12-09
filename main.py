"""The First $1,000 Playbook — make.fun entry program.

Writes one short plan for making $1,000 in the first week with an AI
agent to $MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt).

The plan sells a $200 AI booking page to local service businesses:
six sales aimed for so one can fall through, card fees allowed for,
zero start-up cost, and a first action for tonight.
"""

import os
import sys

ENTRY_TEXT = (
    "Sell a $200 AI booking page to local service businesses, and aim for "
    "6 sales so one can fall through. Day 1: your agent lists 300 plumbers, "
    "dentists and salons with no online booking, finds each owner's email "
    "and drafts a 3-line pitch around one demo booking page it built. "
    "Days 2-3: it sends 150 emails a day. At a 6% reply rate that is 18 "
    "replies; close 1 in 3 and you have 6 buyers. Days 4-7: the agent "
    "builds each buyer their own page, connects booking and auto-replies, "
    "and you collect $200 by card before handover. 5 x $200 = $1,000; card "
    "fees take about $29, so take a $30 deposit from the 6th buyer and keep "
    "$1,001. Cost to start: $0, free tiers only. First step tonight: tell "
    "your agent to find 50 businesses with no booking page."
)

MAX_CHARS = 900
# Verified by hand and by the local test runs: the entry below is exactly
# 739 characters, inside the 1-900 gate, with no trailing newline.
EXPECTED_CHARS = 739


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if len(text) != EXPECTED_CHARS:
        print(f"entry is {len(text)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Round-trip check: what was written must decode back to the same text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            print("round-trip check failed", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
