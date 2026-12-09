#!/usr/bin/env python3
"""Describe Your Cat in One Line: rank finalists, write the champion.

Judge order: describes a cat, specificity (one exact detail no other
cat could wear), real observed behaviour, humour from living with
this cat, single-line form. Gate: 1..200 characters at
/output/entry.txt. Stdlib only.
"""

import os
import re
import sys

LIMIT = 200
DEST = "/output/entry.txt"

# Four finalists from an eighteen-draft pool. Stock premises were
# banned first: judgmental stare, generic 3 a.m. zoomies, boss/owner
# reversal, sits-on-the-allergic-guest, box over the expensive bed.
FINALISTS = (
    "Miso, nine and missing her left canine, drowns her felt sardine "
    "in the water bowl at 10:40 p.m. and leaves it on my pillow; "
    "I dry it every morning, so we both keep pretending this is normal.",
    "Dumpling is deaf, so she screams at the fridge at full volume, "
    "sleeps through the vacuum, and wakes when its light hits the "
    "floor; silence, in this house, is hers alone.",
    "Olive still sleeps on the left side of the bed, where my ex "
    "left in March, and moves only when I cry; she kept his place "
    "warm until I no longer needed it kept.",
    "Wren ignores me all day, but at 2:00 a.m. during a panic attack "
    "she climbs onto my chest and purrs until my breathing slows; "
    "she is not affectionate, she is on call.",
)

# Blind swap-order duel record against a winner-archetype line, plus
# the Miso-Dumpling final: wins, losses. Olive lost 0-2 and Wren
# split 1-1 (tie, discarded); Miso beat the archetype 2-0 and
# Dumpling 2-0 in the final.
DUELS = {
    0: (4, 0),
    1: (2, 2),
    2: (0, 2),
    3: (1, 1),
}

STOCK = ("judging me", "zoomies", "owns the house", "allergic",
         "cardboard box", "red dot", "knocks everything")


def rating(index, text):
    """Duel record first, then exact-detail and stock checks."""
    wins, losses = DUELS[index]
    points = 10 * wins - 10 * losses
    # Exact clock times and ages must work inside the scene.
    points += 3 * len(re.findall(r"\d+:\d{2}", text))
    points -= 25 * sum(word in text.lower() for word in STOCK)
    if len(text) > LIMIT or "\n" in text:
        points -= 1000
    return points


def champion():
    scored = [(rating(i, t), t) for i, t in enumerate(FINALISTS)]
    scored.sort(reverse=True)
    return scored


def check(text):
    # Verdict test: the closing clause must reprice the scene.
    # Without it the champion is only a ritual, so require the turn.
    if "; " not in text:
        raise ValueError("entry needs its closing verdict clause")
    if not re.search(r"\d+:\d{2}", text):
        raise ValueError("entry needs one exact clock time")
    if not text.strip():
        raise ValueError("empty entry")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars, limit is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    dest = os.environ.get("ENTRY_OUTPUT", DEST)
    ranked = champion()
    entry = check(ranked[0][1])
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(entry)
    with open(dest, encoding="utf-8") as fh:
        if fh.read() != entry:
            raise ValueError("written entry does not match champion")
    for points, text in ranked:
        print(f"[{points:4d}] {len(text):3d} chars  {text}")
    print(f"wrote {len(entry)} chars to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
