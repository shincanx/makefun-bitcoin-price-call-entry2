#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — entry 2.

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB
(14:00 UTC), 5 December 2026, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Market read (4 Dec 2026, ~22:15 WIB): BTC ~$51,060 after bouncing off
the $50,093 intraday low — the lowest since 2024. The 3 Dec flush
($58,935 -> $52,853, -10.4%) was set off by the US government's
quantum-safe encryption warning, an advisory that never mentioned
Bitcoin at all.
"""
import os

FORECAST = (
    "BTC $52,880 at 21:00 WIB, 5 Dec 2026. The $50,093 low held twice in "
    "36 hours while the NSA advisory never mentioned Bitcoin — panic, not "
    "a broken thesis. Shorts cover toward $52,884 resistance. Wrong if "
    "$50,093 breaks on a daily close."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"wrote {path}: {len(FORECAST)} chars")


if __name__ == "__main__":
    main()
