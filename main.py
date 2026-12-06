#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single one-line joke about AI agents to /output/entry.txt.

The joke: an agent that apologizes at length for a mistake, then
confidently repeats the same mistake inside the apology itself --
the two most recognizable AI-agent habits (endless apologizing and
confident wrongness) folded into one recursive turn, with the payoff
landing in the last few words ("in the apology").
"""

import os

JOKE = (
    "My AI agent spent ten minutes apologizing for a mistake, "
    "then confidently made the same mistake in the apology."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # and a single line -- no embedded newline anywhere.
    assert 1 <= len(JOKE) <= 280, "joke is %d chars" % len(JOKE)
    assert JOKE.strip(), "joke must not be only whitespace"
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print("Wrote %d characters to %s" % (len(JOKE), path))


if __name__ == "__main__":
    main()
