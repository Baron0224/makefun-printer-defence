#!/usr/bin/env python3
"""The Printer's Defence: one-line printer excuse. v1.

Gate: program writes /output/entry.txt, UTF-8, 1-200 chars,
not only whitespace.

Judge criteria, in order:
1. The office printer's own excuse, first person, right after
   it jammed five minutes before the big deadline.
2. A real laugh on first read, twist landing at once.
3. Original angle, not a stock printer joke.
4. Short and well timed inside 200 characters.
5. Family-friendly plain English, no brands, no links.

Design: the field (38 entries at first look) crowds the stock
angles - ate the page, stage fright, hostage page, toner
strike. None of them needs the deadline. This line makes the
jam itself the verdict: the printer read the filename, saw
final_FINAL_v9, and jammed on principle five minutes before
the deadline. Criterion 1 is literal (jammed, five minutes,
deadline, first person), the twist is the printer as the only
honest reader in the office, and the refusal gives it a
quotable tail instead of a plain apology.
"""

# Revision pass: "page one said" is one beat slow; the filename
# is the joke, so let it arrive first and cut three words. The
# refusal tail stays - it is the quotable turn.
LINE = (
    "I jammed five minutes before your deadline: your file "
    "said 'final_FINAL_v9', and even I could tell that was "
    "a lie. I refuse to print a lie."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
