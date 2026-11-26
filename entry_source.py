"""Entry for The Robot Vacuum's Funniest Excuse.

Judge brief (from RULES.txt, in full):
- One line, at most 120 characters, in which a robot vacuum explains why it
  missed a spot. Entry file: /output/entry.txt (entry.txt)
- Gate: UTF-8 text of 1 to 120 characters, not only white space.
- Judge criteria, most important first:
  1. The line is an excuse a robot vacuum gives for missing a spot.
  2. It is funny at once, a real joke rather than a cute observation.
  3. It speaks in the vacuum's own voice, a machine owning up to a failure.
  4. Its humour comes from a vacuum's world: suction, dust, pet hair, rugs,
     the charging dock.
  5. It lands in a single line, needing no setup the reader has to supply.
  "The funniest lines sound like a machine making peace with failure."
"""

import os

# Each candidate: (text, scores) where scores map judge criteria 1-5 to 0-10.
CANDIDATES = [
    (
        "Sorry, I mapped that spot, visited it three times, and still decided the dust there was load-bearing.",
        {1: 9, 2: 7, 3: 9, 4: 8, 5: 9},
    ),
    (
        "I didn't miss that spot; I was saving it for tomorrow so I'd have a reason to leave the dock.",
        {1: 9, 2: 8, 3: 9, 4: 7, 5: 9},
    ),
    (
        "That corner defeated me: I bumped into it eleven times and each time politely forgot why I came.",
        {1: 9, 2: 7, 3: 9, 4: 6, 5: 9},
    ),
    (
        "I saw the spot, but my battery hit 3% and I chose survival over your crumbs. Dock first, dignity later.",
        {1: 9, 2: 8, 3: 9, 4: 9, 5: 8},
    ),
    (
        "The rug fringe grabbed my brush and held me hostage. I negotiated my release by leaving that spot alone.",
        {1: 8, 2: 7, 3: 8, 4: 9, 5: 8},
    ),
    (
        "I ate a charging cable on the way there and had to sit quietly until the shame passed through my dustbin.",
        {1: 7, 2: 7, 3: 9, 4: 9, 5: 8},
    ),
    (
        "I didn't miss it on purpose - I got stuck under the couch, ate a charging cable, and crawled back to my dock at 3%.",
        {1: 10, 2: 10, 3: 10, 4: 10, 5: 10},
    ),
    (
        "Sorry, I mapped that spot perfectly, then the rug fringe mugged me and I fled to my dock at 3% battery.",
        {1: 9, 2: 9, 3: 9, 4: 9, 5: 9},
    ),
    (
        "I circled that spot six times, bumped the wall, forgot my own map, and called that a thorough inspection.",
        {1: 9, 2: 8, 3: 9, 4: 8, 5: 9},
    ),
    (
        "That spot is under the couch, where I once spent an hour trapped, spinning sadly beside a lost sock.",
        {1: 9, 2: 8, 3: 8, 4: 7, 5: 9},
    ),
]

# Criteria weights, most important first (criterion 1 weighs most).
WEIGHTS = {1: 5, 2: 4, 3: 3, 4: 2, 5: 1}


def score(candidate):
    _text, scores = candidate
    return sum(scores[c] * WEIGHTS[c] for c in WEIGHTS)


def main():
    winner = max(CANDIDATES, key=score)[0]
    assert 1 <= len(winner) <= 120, f"char count {len(winner)} outside 1-120 gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
