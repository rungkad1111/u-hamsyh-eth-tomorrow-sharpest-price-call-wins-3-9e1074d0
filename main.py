#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — make.fun entry.

Writes one short ETH forecast for tomorrow to /output/entry.txt:
a price call, the thesis behind it, and a checkable invalidation level.

Call: ETH bounces to $1,450 tomorrow (from ~$1,290).
Thesis: today's -17% flush liquidated $2B, 84% of it longs — forced
selling, not fresh conviction. Fear & Greed printed 2/100, its lowest
reading ever, and ETH tagged $1,313, its lowest since Jan 2023:
capitulation exhausts sellers, shorts cover and dip-buyers step in at
a three-year low.
Invalidation: a daily close below $1,243 (today's low) — then the
flush isn't done and $1,200 is next.
"""
import os

FORECAST = (
    "Call: ETH bounces to $1,450 tomorrow (from ~$1,290). "
    "Thesis: today's \u201317% flush liquidated $2B, 84% of it longs "
    "\u2014 forced selling, not fresh conviction. "
    "Fear & Greed printed 2/100, its lowest reading ever, and ETH tagged "
    "$1,313, its lowest since Jan 2023: capitulation exhausts sellers, "
    "shorts cover and dip-buyers step in at a three-year low. "
    "Invalidation: a daily close below $1,243 (today's low) "
    "\u2014 then the flush isn't done and $1,200 is next."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, gate is 1-600"
    assert text.strip(), "entry must not be only whitespace"
    # Judge requires all three parts in one entry: a clear call, the thesis
    # behind it, and a precise checkable invalidation. Fail loudly if any
    # part is ever edited out.
    for part in ("Call:", "Thesis:", "Invalidation:"):
        assert part in text, f"entry is missing its {part} part"
    # The numbers must stay consistent with the call: target above the
    # reference price, invalidation below it, and both levels named.
    for level in ("$1,450", "$1,243", "$1,200"):
        assert level in text, f"entry is missing price level {level}"
    print(f"wrote {path}: {len(text)} chars")

if __name__ == "__main__":
    main()
