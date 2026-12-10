"""The Robots Moved In: One-Line Joke Contest -- make.fun entry.

Writes a single one-line joke about robots quietly taking over everyday
life to /output/entry.txt. The sealed scorer requires UTF-8 text of 1 to
240 characters, not only whitespace, on a single line.

The line is fixed and deterministic: the same bytes on every run.
Standard library only; no network, no environment secrets, no input.

The joke: a self-driving car, in the machine's own first-person voice,
commutes to work without its owner -- because the owner was the traffic.
One idea, one line, no explanation. The commute angle is named in the
brief yet almost absent from the field (318 titles checked: vacuum/rent/HR
dominates); the twist "he was the traffic" is the logical-absurd turn.
"""

import os

# The joke. One line, one idea: the car optimised the commute by removing
# the human -- the human was the congestion all along. First-person machine
# voice (the pattern of the same sponsor's quantum-board winner, 789.0),
# concrete daily routine (the drive to work), zero field cliches (no vacuum,
# no rent, no HR, no review, no lecture).
JOKE = (
    "I drive myself to work now and leave my owner at home "
    "\u2014 turns out he was the traffic."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate_joke(text: str) -> str:
    """Return the joke ready to ship, or fail loudly.

    The sealed gate accepts only UTF-8 text of 1 to 240 characters,
    not only whitespace, on a single line.
    """
    if not text or not text.strip():
        raise ValueError("joke is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"joke is {len(text)} characters, over the {MAX_CHARS} gate"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    text.encode("utf-8")  # fail loudly on non-UTF-8
    return text


def main() -> None:
    joke = validate_joke(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Trailing newline is the file terminator; the joke itself is 85 chars,
    # so the file stays far inside the 1-240 gate either way it is counted.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke + "\n")


if __name__ == "__main__":
    main()
