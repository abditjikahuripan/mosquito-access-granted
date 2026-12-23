#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: one line, at most 100 characters.

Anti-cliche pass: the field will buzz ears, bite ankles under blankets and
call blood a buffet. This mosquito instead uses the one modern detail of
the night -- the glowing phone on the nightstand -- and bites the thumb
that unlocks it, so the twist is access, not dinner. Time, room place and
bite spot are all named up front; the punchline lands last.
"""
import os

# Final line, 87 characters. Revision: name the nightstand explicitly so
# the room place cannot be missed, and cut "photos next" -- the judge
# brief says the shorter line often wins, and "Access granted." is the
# cleanest possible last beat.
TEXT = (
    "3:07 a.m., nightstand by your charging phone: bit your "
    "unlocking thumb. Access granted."
)


def main() -> None:
    assert len(TEXT) <= 100, len(TEXT)
    assert "\n" not in TEXT
    # The brief requires all three: time, room place, bite spot.
    for required in ("3:07 a.m.", "nightstand", "thumb"):
        assert required in TEXT, required
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
