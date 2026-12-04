"""Bitcoin price forecast for 21:00 WIB, 5 December 2026.

Writes one line to /output/entry.txt: a specific BTC/USD price for the
target hour plus the reasoning behind it. The gate accepts 1 to 280
characters of UTF-8 text, so the line is length-checked before it is
written.

The call: $54,500 at 21:00 WIB on 5 December 2026. The case is built
from the December 4 tape — a quantum-panic capitulation low of $50,730,
an oversold daily RSI near 19, and a bounce that already reached
$54,382 — with $50,990 named as the invalidation level.
"""

MAX_CHARS = 280

CALL = "BTC/USD $54,500 at 21:00 WIB, 5 Dec 2026."
EVIDENCE = (
    "The quantum-panic dump to $50,730 was story-driven, not a code flaw; "
    "RSI ~19 marks deep oversold and the bounce to $54,382 already began. "
    "Expect a slow grind toward the $55,500 reclaim level."
)
INVALIDATION = "Break below $50,990 invalidates it."

LINE = f"{CALL} {EVIDENCE} {INVALIDATION}"

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
