#!/usr/bin/env python3
"""Entry program for 'The 3-Ingredient Home Recipe That Tastes Expensive'.

Writes one recipe line (at most 160 characters) to /output/entry.txt.
The line names three ordinary ingredients and the one technique that
makes the dish taste like fine dining: a pork chop seared untouched
three minutes a side, basted in foaming butter, finished with half a
lemon squeezed over and a three-minute rest, the way a steakhouse
finishes its chops.
"""
import os
from pathlib import Path

LINE = (
    "Pork chop, butter, lemon: sear 3 min a side untouched, baste "
    "with foaming butter, squeeze half a lemon over, rest 3 min "
    "— crackling crust, steakhouse gloss."
)


def check_line(line):
    """Gate the line before writing: scorer validity + brief completeness.

    The brief's first criterion names three ingredients and the
    elevating trick; a named ingredient the method never uses fails
    it. Each ingredient below must appear twice in effect: once in
    the ingredient list and once applied in the method. The trick
    needs its exact parameters (sear time per side, lemon amount,
    rest time), and the whole dish must stay a fast weeknight cook.
    """
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert "\n" not in line and line.strip(), "line must be one non-blank line"
    lowered = line.lower()
    for ingredient in ("pork chop", "butter", "lemon"):
        assert ingredient in lowered, f"missing ingredient: {ingredient}"
    assert "foaming butter" in lowered, "butter must be applied, not just named"
    assert "half a lemon" in lowered, "lemon must be applied with an exact amount"
    assert "3 min a side" in lowered, "trick needs its exact sear parameter"
    assert "rest 3 min" in lowered, "trick needs its exact rest parameter"
    line.encode("utf-8")  # must encode cleanly for the UTF-8 scorer


def main():
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
