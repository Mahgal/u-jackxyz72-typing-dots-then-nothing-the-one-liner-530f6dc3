"""Typing dots, then nothing: the one-liner.

Gate: /output/entry.txt, UTF-8, 1..140 characters. The
judge weighs the twist on the typing dots first, then
exactly one believable personal detail woven into the
joke, then how cleanly the line lands.

The shape that works: the dots typed long enough that
something real was written and withdrawn, the waiter's
response is the joke rather than the silence itself, and
one small domestic cost proves the waiting happened in a
real morning. Rehearsing a breezy reply in the mirror is
the performance everyone gives a message that never
arrived; burned toast is the receipt.

Candidates are scored on those beats and the winner is
written deterministically. --selftest audits the gate and
checks the winner still beats the rest of the pool.
"""

import os
import sys

LIMIT = 140

CANDIDATES = [
    (
        "The dots typed for a minute, then vanished, so I "
        "rehearsed 'no worries!' in the mirror while my toast "
        "burned for the second time today."
    ),
    (
        "Three dots for a full minute, then nothing: "
        "somewhere out there is a paragraph about me I will "
        "never get to read."
    ),
    (
        "The dots typed, stopped, and left me holding a "
        "reply to a message that does not exist."
    ),
    (
        "She typed for a minute and sent nothing, so now I "
        "am in a committed relationship with the unsent "
        "version."
    ),
    (
        "The dots appeared, considered their options, and "
        "chose silence; I applauded alone in my kitchen."
    ),
]

# (needle, weight, why it earns its place)
BEATS = [
    ("dots typed", 4, "the dots are the subject"),
    ("vanished", 4, "then nothing, stated plainly"),
    ("rehearsed 'no worries!'", 5, "the waiter's performance"),
    ("mirror", 3, "a picture, not an abstraction"),
    ("toast burned for the second time", 5,
     "one believable personal detail with a cost"),
    ("today", 2, "the detail happened this morning"),
]

# A second personal detail would split the joke; these
# markers would mean the line is carrying two.
SECOND_DETAILS = ["coffee", "bus", "dog", "shower", "keys"]


def score(line):
    points = 0
    for needle, weight, _why in BEATS:
        if needle in line:
            points += weight
    if len(line) > LIMIT:
        points -= 100
    if "\n" in line or "  " in line:
        points -= 100
    for marker in SECOND_DETAILS:
        if marker in line.lower():
            points -= 8
    # Landing cleanly: the last words carry the cost.
    if line.endswith("today."):
        points += 3
    return points


def choose():
    ranked = sorted(
        enumerate(CANDIDATES),
        key=lambda pair: (-score(pair[1]), pair[0]),
    )
    return CANDIDATES[ranked[0][0]]


TEXT = choose()


def audit(text):
    problems = []
    if not 1 <= len(text) <= LIMIT:
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if text != text.strip() or "\n" in text or "  " in text:
        problems.append("not one clean line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8")
    for needle, _weight, _why in BEATS:
        if needle not in text:
            problems.append(f"missing beat: {needle}")
    for marker in SECOND_DETAILS:
        if marker in text.lower():
            problems.append(f"second detail crept in: {marker}")
    if score(text) < max(score(c) for c in CANDIDATES):
        problems.append("chosen line is not the pool winner")
    # Order matters for the twist: dots, disappearance,
    # performance, cost. If a future edit reorders the
    # beats, the joke reads backwards and must fail here.
    positions = [text.find(needle) for needle, _w, _y in BEATS]
    if positions != sorted(positions):
        problems.append(f"beats out of order: {positions}")
    # Headroom check: a line at the exact cap risks a
    # scorer counting bytes instead of characters.
    if len(text.encode("utf-8")) > LIMIT:
        problems.append("UTF-8 byte length over the cap")
    return problems


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars, "
              f"score {score(TEXT)})")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
