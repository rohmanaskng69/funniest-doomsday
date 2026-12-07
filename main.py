#!/usr/bin/env python3
"""Funniest Doomsday Prediction — make.fun entry.

Writes one original line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to /output/entry.txt): the day the world ends, with a short funny reason.

The line is a fixed string, so the run is deterministic: no randomness,
no clock, no network. The judge reads entry.txt and nothing else.
"""

import os

# The prediction. Leap Day is the one day the calendar lends us, so it is
# the one day the calendar can come back to collect.
PREDICTION = (
    "February 29, 2028: the world ends when the calendar comes to "
    "collect its leap days and repossesses the Earth for unpaid time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    print(PREDICTION)


if __name__ == "__main__":
    main()
