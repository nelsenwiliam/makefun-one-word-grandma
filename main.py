#!/usr/bin/env python3
"""One Word From Grandma -- make.fun entry.

The single word a grandma would text about AI.

Candidate words judged against the judge's five criteria
(funnier + more grandma-like wins; criteria in order):
  1. reads as the single word a grandma would text about AI
  2. real grandmother's texting voice, warm and a little baffled
  3. funny in one word, joke lands with no context
  4. tied to AI / robots / machines, not a word for any subject
  5. fresh, not the obvious pick, still instantly readable

Shortlist (10):
  BEEPBOOP   -- grandma imitating the robot: funny, robot-tied, fresh. PICK.
  CONTRAPTION-- grandma word for a machine; warm and baffled, only mildly funny.
  WITCHCRAFT -- the classic grandma reaction to new tech; funny, but fits
                any subject, so it loses on criterion 4.
  TINMAN     -- Wizard-of-Oz generation, robot-tied, charming but gentler joke.
  BRAINBOX   -- "brain box", grandma compound, AI-tied, less funny.
  TALKINGBOX -- "talking box", very grandma, machine-tied, less punchy.
  ROBBIE     -- she names the robot; warm, but reads like a person's name.
  SORCERY    -- like WITCHCRAFT, same criterion-4 weakness.
  CLANKY     -- "it's so clanky"; robot adjective, grandma voice, weaker joke.
  HOCUSPOCUS -- grandma magic reaction; same criterion-4 weakness.

BEEPBOOP wins: it is the funniest of the ten in one word (criterion 3),
it is directly machine-tied -- the sound a robot makes (criterion 4),
it is fresh rather than the obvious "robot" / "magic" / "scary"
(criterion 5), and it still reads as exactly what a grandma would text:
her own imitation of the robot, in the classic caps-lock grandma voice
(criteria 1 and 2). Eight bytes, no spaces, no punctuation tricks.

Pure standard library only. Writes the word to /output/entry.txt.
"""

import os
import sys

WORD = "BEEPBOOP"


def output_path() -> str:
    """Where the entry text goes: /output/entry.txt in the grader sandbox."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        # Fallback for local runs where /output is not writable.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main() -> int:
    # Self-check against the gate: UTF-8 text of 1 to 30 characters,
    # not only white space; exactly one word, no spaces.
    assert 1 <= len(WORD) <= 30, "word must be 1-30 characters"
    assert WORD.strip() == WORD and " " not in WORD, "must be exactly one word"
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(WORD)
    print(f"Wrote {WORD!r} to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
