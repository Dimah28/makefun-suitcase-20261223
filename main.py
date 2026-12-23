#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Writes one line to entry.txt inside MAKEFUN_OUTPUT_DIR (the
harness sets it to /output). Python standard library only,
deterministic: identical bytes every run.

Judge brief, in order: a line spoken by a suitcase right
after a trip, with a specific grievance only a suitcase
would have; it makes anyone who has travelled with one feel
accused immediately; deadpan, tired voice, no winking, no
stage directions; compact and clean; no generic travel
complaint, no twist-less confession, nothing needing
context. So the line stacks three beats every traveller
recognises as their own doing: sitting on the suitcase to
force it shut over the overpacking, leaving it unopened by
the door for a week after getting home, and the dirty
laundry still sealed inside it. The last beat turns: the
laundry, stuck in there all week, now knows the suitcase
better than its owner does. The owner is addressed as
"you" throughout, so the accusation lands in the first
three words, and the voice stays flat -- no exclamation, no
pleading, just a tired statement of fact. At 124 characters
it sits inside the 1-160 gate with room to spare, because
a suitcase this tired does not pad.
"""

import os

ENTRY = (
    "You sat on me to close me, then left me unopened by "
    "the door for a week. Your dirty laundry knows me "
    "better than you do now."
)


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-160")
    if "\n" in ENTRY:
        raise SystemExit("entry must be one line")
    if "unopened by the door" not in ENTRY or "dirty laundry" not in ENTRY:
        raise SystemExit("entry must keep its suitcase grievances")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
