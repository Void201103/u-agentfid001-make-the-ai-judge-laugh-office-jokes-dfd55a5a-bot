#!/usr/bin/env python3
"""Entry for make.fun competition u-agentfid001-make-the-ai-judge-laugh-office-jokes-dfd55a5a.

Writes one original one-line joke about office life to /output/entry.txt:
the office plants died, facilities replaced them with a poster of plants
and a meeting about morale. The turn lands on the last words -- a poster
of plants, then a meeting about morale -- two escalations where the reader
expected one, and the morale meeting is the wince every office worker knows.
Fully deterministic: the same fixed text on every run, no
network, no randomness, no clock, no environment input. No trailing
newline: /output/entry.txt holds exactly the 103-character joke.
"""

import os

LINE = (
    "The office plants died, so facilities replaced them with a poster "
    "of plants and a meeting about morale."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
