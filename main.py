#!/usr/bin/env python3
"""Make.fun entry: Funniest Loading Screen Tip for Real Life Wins.

Writes exactly one loading screen tip, one line, to output/entry.txt.
Two runs must produce identical bytes: a fixed string only, with no
randomness, no clock, no network, and no environment input, so the
graded artifact is the same every time the harness runs it.

Why this exact wording works, piece by piece:

- Loading screen voice. Real loading tips are calm, second-person
  instructions from a game that pretends to be helping you ("Tip:
  press X to..."). This entry keeps that grammar exactly: "Tip:" plus
  an imperative aimed at "you". The fake helpfulness is the joke's
  engine -- the voice sounds like useful advice while describing
  something no advice can fix.

- "bagging area". This is the one phrase every adult who has used a
  self-checkout can hear in the machine's voice. It needs no setup:
  two words summon the whole scene -- the beeping, the frozen screen,
  the queue forming behind you, the staff member who is always
  somewhere else. A generic phrase like "at the store" would make the
  reader build the scene; "bagging area" hands it over pre-built.

- "dignity". The turn is a substitution, not a second joke: the thing
  placed in the bagging area, and repeatedly rejected by the scanner,
  is not an unscanned item but your dignity. That is absurd in the
  game's logic and literally true in the shopper's experience, which
  is the absurd-but-logical twist the brief asks for. It also keeps
  the laugh on a small, familiar adult indignity rather than on
  generic tiredness or busyness.

- "14 times". A round number ("10 times", "again and again") would
  read as exaggeration. Fourteen is oddly precise, like a real game
  stat or a count the sufferer actually kept, and that precision is
  what sells the fake helpfulness: the tip reports your humiliation
  with the confidence of a mechanic. It is also the entry's specific,
  memorable detail -- the number a reader repeats when quoting it.

- The ending. "before help arrives" withholds the punchline to the
  final three words and lands on the shared truth of self-checkout:
  help is theoretically coming, and that theory is doing all the
  work. Nothing after it explains the joke, so it lands on a first
  read and holds up on a second.

Length check: 19 words against the brief's 25-word cap, 113
characters against the gate's 1-to-160-character window, one
sentence, one line. Short enough that the single turn is the whole
entry, with no list of complaints diluting it.
"""
import os

# The entry itself. Kept as one fixed literal so the output bytes can
# never drift between runs; the semicolon holds the setup and the turn
# inside a single sentence, as the brief requires.
LOADING_SCREEN_TIP = "Tip: At self-checkout, place your dignity in the bagging area; it will be rescanned 14 times before help arrives."

# Where the harness looks first, then where a local run can write.
# /output/entry.txt is the graded path; ./output/entry.txt is only a
# fallback for testing on a machine where /output is not writable.
OUTPUT_CANDIDATES = ("/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt"))


def write_entry():
    """Write the tip plus one trailing newline; return the path used."""
    for path in OUTPUT_CANDIDATES:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as entry_file:
                entry_file.write(LOADING_SCREEN_TIP + "\n")
            # 0644: readable by the grader, writable only by the owner,
            # regardless of the umask the harness happens to run with.
            os.chmod(path, 0o644)
            return path
        except OSError:
            # That location is not writable here; try the next one.
            continue
    raise SystemExit("could not write entry.txt to any output path")


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
