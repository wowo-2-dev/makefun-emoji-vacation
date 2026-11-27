"""One Emoji, One Dream Vacation — make.fun bounty
Slug: u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35
Prize: $2, deadline Sat 28 Nov 2026 18:55 WIB (28 Nov 2026 11:55 UTC)
Limit: exactly one emoji (sealed gate: UTF-8 text of 1 to 8 characters,
not only white space; the entry is a single code point)

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT
for local testing). Deterministic, no network, no randomness, no I/O
other than the single output file. The file is exactly the entry text,
no trailing newline.

Why 🏖: one glance and you are already there — sun, sand, sea, no
itinerary, no alarm. The beach is the dream almost everyone pictures
first, and this single emoji is the whole postcard.
"""

import os
from pathlib import Path

TEXT = '🏖'  # 1 character (U+1F3D6, single code point) — inside the sealed 1-8 gate.


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
