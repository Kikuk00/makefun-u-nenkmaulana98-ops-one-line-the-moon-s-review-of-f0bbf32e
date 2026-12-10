#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (<=140 chars) in the voice of the Moon reviewing
Earth to /output/entry.txt (and ./output/entry.txt for local testing).

The winning line was chosen from five candidates scored against the
winner-pattern rules (R2: >=2 beats; R3: proper noun + digit-group +
specific time/amount; no em-dash punchline; open with a time/place,
not "I/My + generic"):

  PICKED (138 chars): "Every night at 9 pm, I watch Manhattan blink on
  like a nervous first date. 4.6 billion years in, Earth still tries
  too hard to impress me." -- opens with a specific time, proper noun
  Manhattan, digit-groups 9 and 4.6, concrete Moon observation (Earth's
  lights blinking on), three beats: nightly ritual -> 4.6 billion years
  -> the sting "tries too hard to impress me".

  REJECTED:
  - Bay of Fundy tide line, 142 chars: over the gate.
  - Trimmed Fundy line, 121 chars: weaker kicker, 19 chars of budget
    unused, "After 4.6 billion years" a duller hook than a nightly ritual.
  - "Houston called me a rock in 1969..." (127): quote device is nice,
    but factually loose (Houston never called the Moon a rock) and the
    kicker "they still call me romantic" is softer.
  - "I have dragged the Bay of Fundy..." (107): 33 chars of budget
    unused, thin setup, opens with "I/My + generic".
  - Fundy + staring-back line, 152 chars: over the gate.

Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "Every night at 9 pm, I watch Manhattan blink on like a nervous "
    "first date. 4.6 billion years in, Earth still tries too hard to "
    "impress me."
)

MAX_CHARS = 140


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    text.encode("utf-8")  # must be valid UTF-8
    # The gate counts the whole file, so the trailing newline must also
    # fit inside 140 characters.
    assert len(text) + 1 <= MAX_CHARS, "entry + newline exceeds gate"
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
        # Re-read and verify what actually landed on disk.
        raw = open(path, "rb").read()
        assert raw.decode("utf-8").rstrip("\n") == text
        assert 1 <= len(raw.decode("utf-8")) <= MAX_CHARS
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
