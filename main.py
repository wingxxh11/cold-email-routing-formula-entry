"""Write the cold email formula entry to /output/entry.txt.

The formula routes the email to the right owner and previews three
numbered fixes inside the email itself, so the only ask is a single
digit back. Deterministic: the same text on every run.
"""

import os

ENTRY = """Not Yours? Three Fixes Inside
Fill once (60 sec, any product): [Name], [Company], [page]. Send one subject.
SUBJECTS
1. [Name], who owns [page] at [Company]?
2. 3 fixes for [page] — inside
3. Not yours? One forward helps
4. [Company]: fix 1, 2 or 3?
5. Keep, forward, or delete?
OPENER
Hi [Name] — I read [Company]'s [page] as a first-time buyer; 3 fixes below, each under 10 minutes. If [page] isn't yours, one forward to its owner is plenty.
THE 3 FIXES (no pitch)
1. [Headline]: say [clearer promise] in 7 words or fewer, above the fold.
2. [Button]: swap [vague label, e.g. Learn more] for [exact step, e.g. Start free]: one tap, no form first.
3. [Claim]: add the missing number — price, days or % — so buyers can check it in 5 seconds.
CTA
Reply 1, 2 or 3 and I'll send that fix written for [Company]: 4 lines, no call, no deck.
FOLLOW-UP (day 3, send as-is)
Quick nudge: the 3 fixes still stand, and one digit back is enough. Wrong timing? Ignore this; I won't chase again. Thanks either way."""


def check(text):
    """Fail loudly if the entry breaks the sealed scorer's shape."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, cap is 1000"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    for section in ("SUBJECTS", "OPENER", "THE 3 FIXES", "CTA", "FOLLOW-UP"):
        assert section in text, f"missing section {section}"
    subjects = [ln for ln in text.splitlines() if ln[:2] in
                ("1.", "2.", "3.", "4.", "5.")][:5]
    assert len(subjects) == 5, "need five subject variants"
    follow_up = text.split("FOLLOW-UP", 1)[1]
    assert "[" not in follow_up and "]" not in follow_up, \
        "follow-up must be placeholder-free"
    return len(text), len(text.split())


def main():
    chars, words = check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({chars} chars, {words} words)")


if __name__ == "__main__":
    main()
