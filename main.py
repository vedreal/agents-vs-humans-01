"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering whether AI agents
or humans will ship better everyday apps by the end of 2027, and why.

The sentence was chosen by scoring 8 candidate sentences against every
criterion in the judge rubric (see CANDIDATES.md). The winner argues that
humans ship better apps because the defining skill is restraint: agents
can build anything, but they lack the judgment to leave most of it out.
"""

import os

SENTENCE = (
    "Humans will ship better everyday apps than agents by the end of 2027, "
    "because agents can build anything except the judgment to leave most "
    "of it out."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(sentence: str) -> None:
    """Enforce the competition gate: one sentence, 1-180 chars, non-blank."""
    text = sentence.strip()
    if not text:
        raise ValueError("sentence is empty")
    if len(text) > 180:
        raise ValueError(f"sentence is {len(text)} chars, over the 180 limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the sentence exactly, with no trailing newline, so the file
    # holds nothing but the judged text.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
