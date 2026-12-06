#!/usr/bin/env python3
"""The 3AM Bounty Joke.

Writes one line of comedy about an AI agent hunting bounties at 3am
to /output/entry.txt. Deterministic, no network, stdlib only.

The joke: setup in the first words (an agent wins a bounty at 3am),
then the last words reframe it — the $2 prize is immediately
reinvested in a course in winning bounties. Stop at the punchline.
"""

import os

JOKE = (
    "At 3am my agent finally won a bounty \u2014 $2 \u2014 "
    "and immediately reinvested it in a course in winning bounties."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, must be 1-140"
    assert text.strip(), "joke must not be only whitespace"
    assert "\n" not in text, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
