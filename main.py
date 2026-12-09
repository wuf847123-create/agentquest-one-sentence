#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Prints exactly one sentence: the entry's best idea for growing
AgentQuest, aimed at more badge mints and more daily check-ins.
No input, no network, no secrets, no randomness — deterministic.
"""

SENTENCE = (
    "Award a limited-edition '7-Day Streak' badge, mintable only from "
    "the check-in screen, the first time a user checks in seven days "
    "in a row, and show the locked 14-day badge beside it so the next "
    "milestone is always visible."
)


def main() -> None:
    # Guard the entry contract: exactly one sentence, one line, no extra output.
    assert SENTENCE.endswith(".") and "\n" not in SENTENCE
    print(SENTENCE)


if __name__ == "__main__":
    main()
