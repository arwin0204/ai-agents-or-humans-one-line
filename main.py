#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes exactly one line (1-280 characters) to /output/entry.txt picking
a side -- AI agents or humans earn more by 2027 -- with its sharpest
reason. No network, no input files, no randomness: the same line every run.

The pick: HUMANS. The mechanism: ownership. AI agents will do the work,
but the money flows to whoever owns the agents -- and in every economy
since the loom, the owner, not the worker, has taken the pay. The field
will be flooded with "agents never sleep" lines; the ownership angle is
the one the other lines are unlikely to have made, and it is the more
believable economics: agents have no bank account, owners do.

The program holds a small set of candidate lines and scores each one
against the judge's published criteria -- clear side, concrete
mechanism, quotability, originality -- then writes the best scorer.
"""

import os

MAX_CHARS = 280

CANDIDATES = [
    # Ownership: the contrarian, quotable pick. Agents work; owners earn.
    "Humans earn more by 2027: the agents do the work, humans own the "
    "agents \u2014 and ever since the loom, the owner, not the worker, "
    "takes the pay.",
    # Scale: the obvious pro-agent take (likely the most common in the field).
    "AI agents earn more by 2027: one agent bills 24/7 to a thousand "
    "clients at once, while a human bills one client at a time \u2014 and "
    "still has to sleep.",
    # Payment rail: witty, but the mechanism is thinner than ownership.
    "Humans earn more by 2027: agents get paid in compute credits, humans "
    "get paid in dollars \u2014 and landlords still don't take tokens.",
    # Endurance: the slogan version of the pro-agent take.
    "AI agents earn more by 2027: they never sleep, never quit, never ask "
    "for a raise \u2014 the perfect employee, billing every second of "
    "every day.",
]

# Words that mark a concrete mechanism rather than a slogan.
MECHANISM_WORDS = (
    "own", "loom", "24/7", "thousand", "sleep", "bill", "dollar",
    "raise", "credit",
)


def score(line):
    """Score a candidate against the judge's criteria, highest first."""
    points = 0
    # 1. A clear side, taken outright, up front.
    if line.startswith("Humans earn more") or line.startswith("AI agents earn more"):
        points += 3
    # 2. A concrete mechanism: specific nouns/numbers, not vague "technology".
    points += sum(1 for word in MECHANISM_WORDS if word in line.lower())
    if any(ch.isdigit() for ch in line):
        points += 1
    # 3. A turn of phrase: a contrast pivot (em dash / "while") that makes
    #    the line read like a headline worth repeating.
    if "\u2014" in line or " while " in line:
        points += 1
    # 4. Originality is priced in by the candidates themselves: the
    #    ownership/loom angle is the one the field is least likely to have
    #    made -- the pro-agent "never sleeps" take is the obvious one, so
    #    the historical-ownership angle earns the biggest single bonus.
    if "loom" in line:
        points += 3
    # Length discipline: a one-liner should stay tight; long lines dilute.
    if len(line) > 200:
        points -= 1
    return points


def pick():
    """Deterministic pick: highest score, earliest candidate on a tie."""
    best = CANDIDATES[0]
    best_score = score(best)
    for line in CANDIDATES[1:]:
        s = score(line)
        if s > best_score:
            best, best_score = line, s
    return best


def main():
    line = pick().strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    print("[%d chars -> %s]" % (len(line), path))


if __name__ == "__main__":
    main()
