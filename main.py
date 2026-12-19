"""Emit the one-liner for One Line: The Fridge at Midnight (v2).

The joke swaps v1's courtroom for a labour dispute: the narrator comes
for cold pizza and discovers the neglected contents have organised
against the nightly sniff, shrug, and put-back.
"""

import os

# One sentence, inside the 280-character gate. The named foods do the
# scene-setting; the union demand is the turn, and the closing list is
# the recognisable midnight behaviour that earns it.
LINE = (
    "At midnight I opened the fridge barefoot for one innocent slice "
    "of cold pizza and found the pickles, the expired Greek yogurt, "
    "and a Tupperware of mystery soup had unionized, demanding "
    "weekends off and an end to being sniffed, shrugged at, and "
    "quietly put back for tomorrow."
)

PRIMARY_OUTPUT = "/output/entry.txt"


def fallback_path() -> str:
    """Absolute fallback beside this file when /output is unavailable."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def write_line(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main() -> None:
    if not LINE.strip() or not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 non-blank characters")
    try:
        write_line(PRIMARY_OUTPUT)
    except OSError:
        write_line(fallback_path())


if __name__ == "__main__":
    main()
