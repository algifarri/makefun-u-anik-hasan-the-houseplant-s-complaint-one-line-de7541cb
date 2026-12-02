#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one single-line text message to /output/entry.txt (UTF-8,
90 characters, inside the 1-140 character gate; 17 words, inside
the 20-word cap). Deterministic, standard library only, no network,
no input.

The line itself: after a week without a drop of water, the plant
does not beg -- it files a dry, jealous complaint. The fern across
the room got watered twice; the plant got a motivational poster
about resilience. The twist is the poster: the owner "cared" in
the most useless way possible, and the plant knows it. No
photosynthesis gag, no drama-queen line, no bare "water me" plea --
just a deadpan accusation that lands on its strongest word,
resilience.
"""

import os

LINE = (
    "Seven days without a drop and the fern got watered twice; "
    "I got a poster about resilience."
)


def main() -> None:
    # The grader mounts /output; create it defensively for local runs too.
    # LINE is 90 characters and 17 words: inside both caps.
    # Fail loudly instead of shipping an invalid entry if it ever changes.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert len(LINE.split()) <= 20, "line must be at most 20 words"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
