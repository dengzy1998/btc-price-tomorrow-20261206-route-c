#!/usr/bin/env python3
"""Bitcoin Price Tomorrow entry writer (route-c, momentum / bounce-fade).

Writes the single 280-character forecast to /output/entry.txt
(the path the competition grader expects), or to the path given
as the first argument. Stdlib only, no network, deterministic:
the forecast text is a fixed constant, so every run produces
byte-identical output.
"""

import sys
from pathlib import Path

ENTRY = (
    "BTC $43,000 at 21:00 WIB 6 Dec 2026. "
    "Bounce $41,501-$45,418 ($3,917) faded past its midpoint to $40,843; "
    "61.8% retrace 45,418-0.618x3,917=$42,997, ~$43,000 at the $43,163 largest liq. "
    "ETF outflows $715.6M Dec 3 cap recovery. Above $45,418 invalidates."
)


def main(argv):
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
