#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

A single short, warm letter: it names how the mistake feels, passes on
one honest lesson worth keeping, and leaves the friend steadier and more
willing to keep going. Deterministic: the same bytes on every run.
"""

import os

LETTER = (
    "Hey. I heard what happened, and I'm sorry. That sick feeling in your "
    "stomach right now is the worst part \u2014 worse than the money. I know, "
    "because I did the same thing once: I rushed a transfer, sent coins to "
    "the wrong address, and watched them disappear. I felt stupid about it "
    "for a week. The one thing I wish someone had told me: never move money "
    "while your heart is racing. If you are excited, scared, or rushed, "
    "close the app and come back tomorrow. The money is gone, but the lesson "
    "is yours to keep, and it is worth more than what you lost. You are not "
    "dumb \u2014 you are new, and new people make first mistakes. Take a "
    "breath. You will be steadier next time \u2014 and I will be here. "
    "\u2014 Your friend"
)


def main() -> None:
    # The gate allows 1 to 700 characters; refuse to write an over-long text.
    if not 1 <= len(LETTER) <= 700:
        raise ValueError(f"letter is {len(LETTER)} characters, must be 1-700")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
