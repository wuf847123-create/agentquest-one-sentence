#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Prints exactly one sentence: the entry's best idea for growing
AgentQuest, aimed at more badge mints and more daily check-ins.
No input, no network, no secrets, no randomness — deterministic.

The grader compares /output/entry.txt, so main() also writes that
file: to MAKEFUN_OUTPUT_DIR when it is set (local runs), otherwise
to /output (the grading sandbox).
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
    # Write the sentence where the grader looks for it.
    import os
    from pathlib import Path

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
