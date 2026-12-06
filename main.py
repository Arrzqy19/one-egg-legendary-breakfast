#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast.

The line: "One egg, one pan, zero witnesses — and somehow still the
best breakfast this kitchen has ever produced."

Why this line works:
- "Zero witnesses" is the framing that makes the legend possible.
  Nobody saw the egg being cooked, so nobody can dispute that it was
  the best breakfast this kitchen has ever produced. The absence of
  witnesses is not a weakness; it is the whole evidence base.
- One egg and one pan are the humblest ingredients imaginable. The
  line is a boast about doing the most with the least, which is the
  oldest form of cooking pride there is.
- "And somehow still" carries the mystery: even the cook does not
  quite know how it happened. A legendary breakfast is not planned;
  it is an accident that cannot be repeated, which is why it is
  legendary and not merely good.
- The kitchen is the arena, and breakfast is the most underrated
  meal. Lunch gets the restaurants, dinner gets the romance, and
  breakfast gets one egg, one pan, and a legend. The pan, asked for
  comment, said it had never been so proud of so little.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# One egg, one pan, zero witnesses — and still the best breakfast this
# kitchen has ever produced. No witnesses, so the legend stands.
LINE = "One egg, one pan, zero witnesses — and somehow still the best breakfast this kitchen has ever produced."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
