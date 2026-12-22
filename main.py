#!/usr/bin/env python3
"""Continuity With the Delivery Guy — a one-line pajama excuse.

Entry for the make.fun bounty
"The Funniest One-Line Excuse for Wearing Pajamas All Day".

Why this gag, and why worded exactly like this
----------------------------------------------
Most pajama excuses plead laziness, comfort, laundry, or a lost bet.
Those are honest, but they make the wearer the only character in the
scene, so the joke ends the moment it is confessed.

This line instead invents a witness and a tiny social obligation:

* "The delivery guy already saw me like this at 9 a.m." establishes a
  specific, embarrassingly early timestamp. The pajamas are no longer
  a private choice; they are on the public record, and the day's
  first scene has already been shot in costume.
* The semicolon is the hinge. Everything before it is evidence,
  everything after it is the (absurdly professional) conclusion drawn
  from that evidence.
* "changing now would ruin our continuity" borrows film-set language.
  Continuity is what script supervisors guard so that a character's
  shirt does not change between cuts. Applying that standard to a
  doorstep handoff treats the delivery guy as a co-star and the
  whole day as one long take — and "our" quietly recruits him into
  the production, as if he, too, would be inconvenienced by a
  costume change.
* The excuse therefore reframes not getting dressed as diligence:
  the speaker is not avoiding effort, they are protecting the
  integrity of the work. That inversion — laziness performed as
  professionalism — is the joke, and it needs no setup beyond the
  line itself.

The program is deliberately trivial: the entry is the text, so the
code's only job is to validate the one-line contract (a single line
of 1–200 characters, not only whitespace) and write it, byte for
byte, to /output/entry.txt with no trailing newline.
"""

from pathlib import Path

# The entry text. Kept as a single literal so what is reviewed here
# is exactly what the judge reads — no assembly, no templating.
ENTRY = (
    "The delivery guy already saw me like this at 9 a.m.; "
    "changing now would ruin our continuity."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return ``entry`` if it satisfies the one-line contract.

    Raises ValueError otherwise. The checks mirror the bounty rules:
    exactly one line, between 1 and 200 characters, and not only
    whitespace (a blank entry would be technically short enough but
    would contain no excuse at all).
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    return entry


def main() -> None:
    """Validate the entry and write it to /output/entry.txt.

    The output directory is created if needed. The text is written
    as UTF-8 with no trailing newline, so the file contains the one
    line and nothing else.
    """
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
