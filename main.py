#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt: a streak-gated badge
that ties daily check-ins to badge mints.
"""

import os

SENTENCE = (
    "Put every holder's check-in streak on their public profile and let a "
    "7-day unbroken streak unlock a badge mintable only while the streak is "
    "alive, so one missed day costs the badge itself."
)


def main() -> None:
    text = SENTENCE.strip()
    lines = text.splitlines()
    assert len(lines) == 1, "entry must be exactly one line"
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
