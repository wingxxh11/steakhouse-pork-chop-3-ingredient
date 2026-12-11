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


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
