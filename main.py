"""Bitcoin price forecast for 21:00 WIB, 5 December 2026.

Writes one line to /output/entry.txt: a specific BTC/USD price for the
target hour plus the reasoning behind it. The gate accepts 1 to 280
characters of UTF-8 text.
"""

LINE = (
    "BTC/USD $54,500 at 21:00 WIB, 5 Dec 2026. The quantum-panic dump to "
    "$50,730 was story-driven, not a code flaw; RSI ~19 marks deep oversold "
    "and the bounce to $54,382 already began. Expect a slow grind toward "
    "the $55,500 reclaim level. Break below $50,990 invalidates it."
)

assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars, limit 280"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
