"""Predict Solana's lowest price in the next 24 hours.

Call (verified 8 Dec 2026 ~22:11 WIB):
- SOL was trading near $59.69, down roughly 17% over the prior 7 days.
- The Dec 5 low was $53.02 and the Dec 6 low was $56.49, so the
  recent swing low sits just above $53.
- The driver is a security selloff: weak hands and leveraged longs are
  being flushed, and selloffs of this kind tend to overshoot the last
  swing low rather than stop exactly at it.

Prediction: the selloff snaps the Dec 5 low of $53.02 and hunts the
stops sitting just below it, printing a low of $52.86 before buyers
step back in. The number is a point forecast, not a range, because the
bounty requires a single predicted low price.

The program is deterministic and offline: it writes one fixed line to
entry.txt. No network, no third-party packages, pure Python stdlib.
"""

import os
import sys

ENTRY_LINE = "$52.86 — the security selloff snaps the Dec 5 low $53.02 and hunts the stops below."

FORBIDDEN = ("\n", "\r", "\v", "\f", "\0")


def validate(line):
    """Return True only if the line is a valid single-line entry."""
    if not isinstance(line, str):
        return False
    if not line.strip():
        return False
    if not 1 <= len(line) <= 180:
        return False
    if any(ch in line for ch in FORBIDDEN):
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main(argv):
    args = argv[1:]
    if len(args) > 1 or (args and args[0] not in ("--check",)):
        sys.stderr.write("usage: python3 main.py [--check]\n")
        return 2

    if args and args[0] == "--check":
        print("chars: %d" % len(ENTRY_LINE))
        print("valid: %s" % validate(ENTRY_LINE))
        return 0 if validate(ENTRY_LINE) else 1

    if not validate(ENTRY_LINE):
        sys.stderr.write("error: entry line failed validation\n")
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_LINE)
    os.chmod(out_path, 0o644)
    # Read-back guard: the grader reads entry.txt, so prove on disk that
    # what we wrote is byte-identical to ENTRY_LINE before claiming success.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != ENTRY_LINE:
        sys.stderr.write("error: entry.txt does not match ENTRY_LINE\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
