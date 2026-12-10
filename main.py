#!/usr/bin/env python3
"""Write one short, warm letter to /output/entry.txt.

Competition: Write the Letter a Friend Needs After Their First Crypto Mistake.
Gate: entry.txt must be UTF-8 text of 1-700 characters, not only whitespace.
Stdlib only. Output dir from sys.argv[1] (default /output).

Revision notes (self-check read-back of draft v1, 631 chars):
- "replaying the click" was vague; now names the concrete moment.
- "how you size your next bet" was jargon; now plain spoken.
- Ending kept: a clear turn back toward the friend, and a promise to stay.
"""

import os
import sys

LETTER = (
    "Hey. I heard what happened, and I am sorry. That sick feeling in your "
    "stomach, the one that keeps replaying the moment you hit send, I know "
    "it. I have sat with it too.\n"
    "\n"
    "Here is the one thing I wish someone had told me after my first loss. "
    "The money is gone, but the lesson is yours to keep, and it is worth "
    "more than what you lost if you let it change how much you risk next "
    "time. Never put in more than you can watch disappear without it "
    "changing your week.\n"
    "\n"
    "You are not stupid. You are new, and new costs something. Step away "
    "from the charts for a few days. Come back when your hands stop "
    "shaking, and bring the lesson with you. I will be here."
)


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LETTER
    if not (1 <= len(text) <= 700):
        raise SystemExit("letter length %d outside 1-700" % len(text))
    if not text.strip():
        raise SystemExit("letter is only whitespace")
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
