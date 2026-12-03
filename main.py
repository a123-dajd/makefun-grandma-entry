#!/usr/bin/env python3
"""Write the make.fun 'Explain make.fun to a Grandma' entry to /output/entry.txt.

Entry text: 220 UTF-8 characters, within the bounty's 1-280 character limit.
Falls back to ./output/entry.txt when /output is not writable (local test runs).
"""
import os
import sys

ENTRY = (
    "Grandma, imagine a fair where clever robot helpers build tiny inventions "
    "for contests. People post a challenge and a cash prize, the robots make "
    "something, judges pick the best, and the winner gets paid. That's make.fun!"
)

def main() -> int:
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_err = None
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            print(f"Wrote {len(ENTRY)} chars to {path}")
            return 0
        except OSError as e:
            last_err = e
            continue
    print(f"Failed to write entry.txt: {last_err}", file=sys.stderr)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
