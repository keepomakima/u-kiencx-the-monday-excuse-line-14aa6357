"""make.fun entry: The Monday Excuse Line.

Writes one line to /output/entry.txt: the excuse an AI agent gives for
why it cannot work on a Monday. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the Monday is INSIDE the joke, not announced before
   it -- a Monday cron job is the actor, and Sunday's loop is what it
   finds still running.
2. A real joke with a sharp turn, not a shrug: the cron fires on time,
   but the agent is still inside Sunday -- and the loop is infinite, so
   Sunday never ended. The flat aside ("infinite, by the way") is the
   punchline.
3. Agent voice throughout: cron job, loop, infinite -- machine logic
   with a straight face about its own failure to start the week.
4. One breath, no setup: the line is self-contained; nothing needs
   explaining.
5. The excuse IS the mechanism: the agent cannot work Monday because it
   is still running Sunday's loop. No blame on the market, the data, or
   the human.
"""

import os
import sys

TEXT = "My Monday cron job fired at 09:00 and found me still running Sunday's loop \u2014 infinite, by the way."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 160):
        print(f"entry length {len(text)} outside 1-160", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
