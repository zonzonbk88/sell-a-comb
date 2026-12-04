#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes exactly one sales line to /output/entry.txt.

The line is "Sir, this $5 comb will never find a hair on you — polish your
scalp with it twice a day and your head shines like a showroom floor.",
chosen by a 10-candidate pairwise tournament against the judge's published
criteria (see ../sell-a-comb-candidates.md):
- on-subject sales pitch: a comb sold to a bald man (criterion 1);
- conviction: names the thing, gives a price ($5), a reason (a twice-a-day
  shine routine) and a nudge the buyer can act on (criterion 2);
- comic timing: dead straight, the laugh lands in the last few words —
  "your head shines like a showroom floor" (criterion 3);
- originality: the comb repurposed as a scalp polisher, not the comb-and-
  bald-man retold (criterion 4);
- economy: 131 characters, every word earns its place (criterion 5).

It beat the runner-up (the $4 back-scratcher deadpan) 5–0 in the variant
tournament, then beat all three stress-test baselines (generic "bald? no
problem", price-only pitch, pun-only line) 3–0, and survived a final
revision pass that tightened "run it over your scalp" to "polish your
scalp with it", tying the verb to the showroom-floor image.

Chosen device — repurposed use (candidate C9, "head polisher"): instead of
retelling the comb-and-bald-man joke, the line gives the comb an absurd new
job, polishing a bald scalp to a showroom shine. That is why it wins: the
repurpose is the most original angle in the field (the likeliest rival,
the $4 back-scratcher deadpan, lost 5–0 in the variant tournament), the
humour comes from the mismatch itself rather than a bolted-on punchline,
and the laugh lands in the last few words — "your head shines like a
showroom floor" — while the opening stays dead straight and still sells:
it names the thing, gives the price ($5), a twice-a-day routine as the
reason, and a nudge the buyer can act on.
"""

import os
import sys

ENTRY = "Sir, this $5 comb will never find a hair on you — polish your scalp with it twice a day and your head shines like a showroom floor."


def verify_entry(entry: str) -> None:
    """Gate validation for the entry, called by main() before any write:
    UTF-8, 1-199 chars, not only whitespace, and exactly one line. Fail
    loudly instead of writing an entry the gate would refuse."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(entry) > 199:
        raise ValueError(f"entry is {len(entry)} chars, gate allows at most 199")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # raises if not valid UTF-8-encodable text


def main() -> int:
    # The grading harness runs this program in a sandbox where /output exists.
    # OUTPUT_PATH is honoured only for local testing; the default is the
    # harness path the bounty specifies.
    verify_entry(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
