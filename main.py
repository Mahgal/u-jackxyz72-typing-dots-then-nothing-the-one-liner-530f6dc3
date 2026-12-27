"""Typing Dots, Then Nothing: The One-Liner Contest.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
140 characters. The judge weighs the twist on the typing
dots first, then exactly one believable personal detail
woven into the joke, then how cleanly the line lands.

How the line was built:
- The dots typed for a full minute, so the silence is not
  a typo being fixed; something was written and withdrawn.
- The waiter's response is the joke: rehearsing a breezy
  "no worries!" in the mirror is the exact performance
  everyone gives a message that never arrived.
- One personal detail only: toast burned for the second
  time today. It proves the waiting had a cost in an
  ordinary morning, and it is small enough to believe.
- The punch lands on the last words, so the line reads
  clean in one pass and needs no setup.

The program writes the line deterministically; --selftest
audits the gate length and every beat the judge weighs.
"""

import os
import sys

TEXT = (
    "The dots typed for a minute, then vanished, so I "
    "rehearsed 'no worries!' in the mirror while my toast "
    "burned for the second time today."
)

LIMIT = 140


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the typing dots": "dots typed" in text,
        "then nothing": "vanished" in text,
        "the rehearsed reply": "rehearsed 'no worries!'" in text,
        "one personal detail": "toast burned for the second time" in text,
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
