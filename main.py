#!/usr/bin/env python3
"""Last Words at 1 Percent — account B (Slothana / keen-panda-72).

Writes the phone's own last words as its battery hits 1% to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Deterministic: the same single line on every run, no trailing newline.
"""

import os
import sys

# DRAFT v1 (written first, then revised in-session):
#   "I used my last 1% deleting your search history. You're welcome. Tell no one I was ever here."
# REVISION v2: cut the filler, keep the punch.
#   - "I used" -> "Spent" (tighter, phone-voice, no throat-clearing)
#   - "Tell no one I was ever here." -> "I was never here." (the phone
#     erasing itself is the joke; saying it shorter lands it harder)
# REVISION v3 (fix-up): add the self-erasing twist.
#   - "You're welcome." -> ", including this message." (the phone deletes
#     its own last words too — the message you're reading is already
#     gone, which makes "I was never here." land as a second punchline
#     instead of a repeat)
#   Angle: not begging the charger, not promising to behave — the phone
#   spends its final percent as a loyal accomplice, deleting the owner's
#   search history, then denies it ever existed.
LINE = "Spent my last 1% deleting your search history, including this message. I was never here."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
