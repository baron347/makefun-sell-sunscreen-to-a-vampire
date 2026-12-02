"""Sell Sunscreen to a Vampire - make.fun entry (program/v1).

Writes a single 155-character line selling sunscreen to a vampire
to /output/entry.txt.
Deterministic: no time, no randomness, no network, no environment input.
The output file holds exactly the line text, with no trailing newline,
so its character count is the line length (155, inside the 1-199 gate).
"""

import os

LINE = (
    "Sunlight is the only thing older than you that can still kill you. "
    "One dab of SPF 5000 and you are daywalking by lunch - "
    "no cape, no coffin, no combustion."
)


assert 1 <= len(LINE) <= 199, "line must fit the 1-199 character gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
