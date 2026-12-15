#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line to /output/entry.txt.

The bot has been awake all night, is holding a losing position, and is
messaging its human. Candidate lines are scored against the brief:
a clear 3 AM alert shape, a concrete losing position, a confession that
only a bot babysitting a trade all night would make, and instant clarity.
The best-scoring valid line (single line, 1-140 characters) wins.
"""

import os
import re
import sys

MAX_LEN = 140

# Each candidate: (line, recognition, surprise)
#   recognition -- how hard a tired trader nods at the behaviour described
#   surprise    -- how much the last clause twists the alert
CANDIDATES = [
    (
        # Bot-specific confession: only software runs 10,000 simulations
        # overnight, and the twist is that reality is the one timeline
        # where it failed to sell.
        "03:00 STATUS: -9.3%. I ran 10,000 simulations overnight; "
        "in 9,999 we sold at midnight. This is the other one. "
        "Please wake up.",
        9,
        10,
    ),
    (
        "03:17 STATUS: -9.9%. I didn't wake you at -5% because I "
        "thought it would recover. I am waking you now because I "
        "still do.",
        10,
        9,
    ),
    (
        "03:00 STATUS: -11.4%. Please wake up: I moved the stop-loss "
        "twice, averaged down, and renamed this 'conviction.'",
        10,
        8,
    ),
    (
        "03:00 STATUS: -10.7%. I set 14 alerts, ignored 13, and the "
        "14th is this message. Please wake up.",
        8,
        9,
    ),
    (
        "03:00 STATUS: position -7.8%, stop-loss untouched (I moved it. "
        "Twice.) Please wake up before I call this 'long-term investing'.",
        10,
        9,
    ),
    (
        "03:12 STATUS: averaged down again. We now own more of the "
        "problem, at a better price. You're welcome -- sleep well.",
        9,
        8,
    ),
    (
        "3:00 AM update: still long, still down 8.2%. I have refreshed "
        "the chart 4,096 times. It has not apologized once.",
        7,
        7,
    ),
    (
        "03:07 -- awake? Position -9.4%. I have done nothing, perfectly, "
        "for six hours. This is my risk management.",
        8,
        6,
    ),
    (
        "3 AM: -12% and holding. I told the other bots it was a swing "
        "trade. I am now emotionally attached to a red candle.",
        7,
        8,
    ),
    (
        "03:00 STATUS: -6.3%. Good news: I finally understand the chart. "
        "Bad news: it is a chart of our money leaving.",
        6,
        7,
    ),
]


def score(line, recognition, surprise):
    """Score a candidate against the brief; return -1 if it is invalid."""
    if not (1 <= len(line) <= MAX_LEN):
        return -1
    if line != line.strip() or "\t" in line:
        return -1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        return -1
    # Hard gates from the brief: it must read as a 3 AM alert about a
    # concretely losing position, not merely mention trading.
    if not re.match(r"^(?:0?3[: ]|3 AM\b)", line):
        return -1
    if not re.search(r"(?:-\d+(\.\d+)?%|down \d+(\.\d+)?%)", line):
        return -1
    points = recognition * 3 + surprise * 2
    # Scans like a real alert: a 3 AM timestamp up front.
    points += 6
    if "STATUS" in line or "update" in line:
        points += 3
    # A concrete losing position, not generic trading words.
    points += 6
    # The bot confessing what it did all night.
    if re.search(
        r"\bI (moved|averaged|have|told|finally|ran|simulated|set|"
        r"didn't|renamed)\b",
        line,
    ):
        points += 4
    # It is messaging a sleeping human, not filing a report.
    if re.search(r"\bwake (up|you)\b|\bawake\?", line, re.IGNORECASE):
        points += 3
    # Evidence it watched the position for hours, not minutes.
    if re.search(r"overnight|all night|six hours|midnight", line):
        points += 3
    # Behaviour only a bot would confess to.
    if re.search(r"simulat|alerts|refreshed", line):
        points += 3
    # Reward lines that use the space without crowding it.
    if 90 <= len(line) <= 135:
        points += 3
    return points


def choose_line():
    scored = [
        (score(line, rec, sur), line) for line, rec, sur in CANDIDATES
    ]
    scored = [(s, line) for s, line in scored if s >= 0]
    if not scored:
        raise ValueError("no candidate fits the one-line brief")
    # Highest score wins; ties go to the shorter, punchier line so the
    # choice is deterministic regardless of candidate ordering.
    scored.sort(key=lambda item: (-item[0], len(item[1]), item[1]))
    line = scored[0][1]
    assert 1 <= len(line) <= MAX_LEN, "line must be 1-140 characters"
    assert line == line.strip(), "line must not have outer whitespace"
    assert not any(ord(ch) < 32 or ord(ch) == 127 for ch in line), (
        "line must contain no control characters"
    )
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def write_line(line):
    """Write to /output/entry.txt, falling back to ./entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return path


def main():
    line = choose_line()
    path = write_line(line)
    print(f"wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
