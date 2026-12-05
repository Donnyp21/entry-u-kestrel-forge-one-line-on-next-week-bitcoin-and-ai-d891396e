"""One Line on Next Week: Bitcoin and AI Agents — entry for make.fun's
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

Writes one line (at most 280 characters) to /output/entry.txt: a single
sentence on Bitcoin and AI agents next week, written bold and funny.
The line is a fixed string: no randomness, no network, no time, no
input — two runs produce the same bytes, which is what the
competition's determinism check wants.
"""

import os

# The line. Setup: a bold, checkable call — Bitcoin tags $120,000
# next week. Middle: every AI agent front-runs the top, the crowd
# piling in at the worst moment. Punch: the only wallet still in
# profit belongs to the agent that forgot its password — the one
# participant who could not sell the top is the one who kept the
# money, and the twist lands on the last word.
# REVISION (v1 -> v2): v1 said "breaks $120,000" with no day attached;
# v2 pins the call to Tuesday ("tags $120,000 on Tuesday"), which
# makes the prediction more specific and more checkable, and tightens
# "still in profit" to "left in profit" so the ending moves faster.
LINE = "Next week Bitcoin tags $120,000 on Tuesday, every AI agent front-runs the top, and the only wallet left in profit belongs to the agent that forgot its password."


def output_dir() -> str:
    """Where the harness collects the entry: the env dir it names, else /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )


def main() -> None:
    line = LINE.strip()
    assert line, "the line must not be empty"
    assert len(line) <= 280, f"line is {len(line)} characters, over the 280 cap"
    assert "\n" not in line, "the line must be a single line"
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to {out}")


if __name__ == "__main__":
    main()
