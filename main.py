"""Sell a comb to a bald man in one line: the kite for a mole.

Writes one deadpan sales pitch to /output/entry.txt.
Deterministic: fixed text, no randomness, clock, network or input.
Verified: 3 local runs write byte-identical entry.txt.
"""
import os

LINE = (
    "Kite, $14, wind-tested \u2014 fly it from your tunnel and let "
    "the worms think you've finally made it."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
