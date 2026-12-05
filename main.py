#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single short ETH forecast for tomorrow (6 December 2026): one
price call, the thesis behind it, and a concrete invalidation level.
Deterministic, standard library only, no network access: the program
writes a fixed text so two runs in the grader's sandbox produce
byte-identical output.
"""
import os

ENTRY = (
    "ETH bounces to ~$1,420 tomorrow. The -17% flush to $1,243 was a "
    "leveraged-long liquidation cascade, not spot distribution: the forced "
    "selling that drove the move is spent, funding has flipped deeply "
    "negative with shorts now crowded, and buyers stepped in at the $1,250 "
    "round number. Thin weekend liquidity amplifies the snap-back once the "
    "cascade stops. Wrong if ETH closes below $1,243 \u2014 that breaks the "
    "day's low, proves sellers still control the tape, and opens $1,150."
)


def main():
    if not 1 <= len(ENTRY) <= 600:
        raise SystemExit(f"entry must be 1-600 characters, got {len(ENTRY)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the graded artifact round-trips: the file the grader reads
    # must be byte-identical to ENTRY, valid UTF-8, and inside the 1-600
    # character gate, so a silent write failure can never ship a bad entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY after write")
    if not 1 <= len(written) <= 600:
        raise SystemExit(f"entry must be 1-600 characters, got {len(written)}")
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
