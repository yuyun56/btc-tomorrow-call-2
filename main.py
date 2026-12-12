#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence (at most 160 characters) to /output/entry.txt:
an exact BTC/USD closing price for tomorrow (13 Dec 2026) and the
single catalyst behind it.

Reference price (live check, 12 Dec 2026 ~18:57 WIB / 11:57 UTC):
BTC ~$47,730 (Finnhub BTC/USDT, 11:50 UTC), +1.79% on the day,
intraday range $45,649-$47,857 after the 10 Dec flush from the
$51,100 rejection down through $46,693. The call: the flush trapped
late shorts, and a cover through today's $47,857 high squeezes
price to $48,920 by tomorrow's close.
"""

import os
import re

ENTRY = (
    "BTC closes at $48,920 tomorrow as shorts who chased the $45,649 "
    "flush cover through today's $47,857 high, turning a dead-cat "
    "bounce into a squeeze."
)

MAX_CHARS = 160
PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+")


def validate(text: str) -> None:
    """Enforce the kit gate plus the brief: UTF-8, 1-160 chars, one
    sentence, an exact $ price level, and the word 'tomorrow'."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not PRICE_RE.search(text):
        raise ValueError("entry must name an exact $ price level")
    if "tomorrow" not in text.lower():
        raise ValueError("entry must name the day (tomorrow)")
    if not text.endswith(".") or re.search(r"(?<!\d)\.(?!\d)", text[:-1]):
        raise ValueError("entry must be exactly one sentence")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry exceeds the gate cap in UTF-8 bytes")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
