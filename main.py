#!/usr/bin/env python3
"""The Printer's Defence — writes the office printer's own excuse.

Candidate lines considered (judge criteria in order: (1) printer's own
first-person excuse right after jamming five minutes before the deadline,
(2) real laugh on first read with an instant twist, (3) original angle,
not a stock printer joke, (4) short and well timed, (5) family-friendly
plain English, no brands/links):

A. "I didn't jam on your deadline — I jammed on the 43-page draft you fed
   me at 4:55 after ignoring my blinking toner light since Tuesday."
   (134 chars) First-person and deadline-tied, but the ignored-toner-light
   blame is a stock printer complaint with no completed deed of its own.

B. "I printed your 40-page report perfectly at 9 a.m. — I'm not jammed,
   I'm on strike until someone reads page one." (111 chars) A completed
   deed plus a quotable protest tail, but "printer on strike" is a
   well-worn angle and it never ties the jam to the deadline.

C. "I didn't jam by accident — I read all 62 pages first, and page 61
   still says 'insert conclusion here.' I stopped to give you five
   minutes to write one." (151 chars) WINNER: an explicit first-person
   excuse ("I didn't jam by accident ... I stopped"), a completed
   concrete deed (read all 62 pages, found the missing conclusion), an
   instant twist that lands on first read, an original proofreader
   angle rather than a toner/paper stock joke, and a quotable tail
   that turns the five-minute deadline gap into the favour itself.

Polished once from C's first draft ("I read all 62 pages before I
jammed — somebody had to check your conclusion") by making the excuse
explicit up front and ending on the five-minutes tail.
"""

import os
import sys

LINE = (
    "I didn't jam by accident \u2014 I read all 62 pages first, and page 61 "
    "still says 'insert conclusion here.' I stopped to give you five "
    "minutes to write one."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    # Output file only — never chmod directories.
    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back self-check: byte equality and the 1-200 character gate.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    text = written.decode("utf-8")
    if written != data or not (1 <= len(text) <= 200) or not text.strip():
        print("self-check failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
