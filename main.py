"""The Cold-Email Subject Line Formula -- make.fun entry (pure stdlib).

Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1..280 characters,
not only whitespace. Task: ONE reusable fill-in subject-line formula plus
ONE filled example, under 40 words total. Judged pairwise on
practicality (a busy stranger opens it), specificity (concrete recipient /
offer details, no vague praise), reusability (few, obvious slots), and
craft (example follows the formula exactly). Brevity helps only as far as
it aids understanding; cleverness for its own sake does not count.

Candidates considered, with honest critique:

1. "[Company]'s [metric] could rise [x%] -- here's how"
   / "Northwind's demo bookings could rise 30% -- here's how"
   Critique: the classic pitch shape, and it reads like one. An
   unverifiable percentage from a stranger is the exact pattern a busy
   thumb deletes; "here's how" is clickbait with no concrete detail
   about the recipient. Specificity is fake (a number, not a fact).

2. "Saw [trigger]: [outcome] for [team] in [timeframe]?"
   / "Saw your Austin launch: 20 booked demos for sales in 14 days?"
   Critique: a real trigger plus a quantified outcome is strong, but
   the promise ("20 booked demos") is a claim the sender cannot know,
   and four slots where two demand invention invite exactly the vague
   filling the judge punishes. Good skeleton, dishonest example risk.

3. "Quick idea: cut [costly process] from [old] to [new]"
   / "Quick idea: cut invoice chasing from 6 days to 2"
   Critique: before/after numbers are concrete and the line is short,
   but nothing in it is about THIS recipient -- it could be blasted to
   ten thousand inboxes unchanged, so it reads as mass mail and gives
   the stranger no reason to believe it concerns them.

4. "[Similar company] cut [pain] by [x%] -- [Company] next?"
   / "Shopify cut churn by 18% -- Northwind next?"
   Critique: borrowed proof. Name-dropping a famous logo the sender may
   not even serve reads as spam, "next?" is a gimmick, and the formula
   only works for senders with a marquee case study -- poor reusability
   for an ordinary outreach team.

5. "[Name], [Company] is losing [amount] to [leak] -- fixed in [time]?"
   / "Maya, Northwind is losing $4k/mo to broken checkout links -- fixed in 10 minutes?"
   Critique: quantified loss is specific and urgent, but the dollar
   figure is invented precision: a stranger who knows their own numbers
   sees a made-up one and deletes. Five slots is also a lot to fill
   honestly for every recipient.

6. "[Name], [observable flaw] at [Company] -- fixable in [time]?"
   / "Maya, 3 broken checkout links at Northwind -- fixable in 10 minutes?"
   Critique: every slot forces a fact the sender must actually go and
   see (a name, a countable flaw, the company) except the last, which
   prices the reader's effort instead of promising a result. It reads
   like a helpful note from someone who looked, not a pitch: curiosity
   comes from "which links?" -- a real question with a real answer in
   the email -- not from withheld clickbait. Four obvious slots refill
   for any recipient, offer, or sender (a recruiter, an agency, a SaaS
   rep) without rewriting, and the example mirrors the formula word
   for word so the fill-in is unmistakable.

Winner: candidate 6. It is the only one whose specificity cannot be
faked by filling slots lazily -- "[observable flaw]" demands homework,
which is precisely what makes a busy stranger open -- while the closing
"fixable in [time]?" keeps the ask tiny and honest. No percentage
promises, no borrowed logos, no gimmicks.
"""

import os
import re
import sys

FORMULA = "[Name], [observable flaw] at [Company] — fixable in [time]?"
EXAMPLE = "Maya, 3 broken checkout links at Northwind — fixable in 10 minutes?"
ENTRY = "Formula: " + FORMULA + "\nExample: " + EXAMPLE + "\n"

MAX_CHARS = 280
MAX_WORDS = 40  # task: under 40 words total


def validate(text):
    """Enforce the gate plus the task shape; raise ValueError if unfit."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    text.encode("utf-8")  # gate: UTF-8 text
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry is %d chars, gate allows 1..%d"
                         % (len(text), MAX_CHARS))
    words = text.split()
    if len(words) >= MAX_WORDS:
        raise ValueError("entry is %d words, task allows under %d"
                         % (len(words), MAX_WORDS))

    lines = [ln for ln in text.strip().splitlines() if ln.strip()]
    if len(lines) != 2:
        raise ValueError("entry must be exactly a formula line and an "
                         "example line, got %d lines" % len(lines))
    if not lines[0].startswith("Formula: "):
        raise ValueError("first line must start with 'Formula: '")
    if not lines[1].startswith("Example: "):
        raise ValueError("second line must start with 'Example: '")
    formula = lines[0][len("Formula: "):]
    example = lines[1][len("Example: "):]

    slots = re.findall(r"\[[^\[\]]+\]", formula)
    if len(slots) < 3:
        raise ValueError("formula needs at least 3 fill-in slots, got %d"
                         % len(slots))
    if "[" in example or "]" in example:
        raise ValueError("example must be filled in, no placeholders left")

    # The example must follow the formula exactly: every literal fragment
    # between slots appears verbatim, in order, in the example.
    literals = [part for part in re.split(r"\[[^\[\]]+\]", formula) if part]
    pos = 0
    for literal in literals:
        found = example.find(literal, pos)
        if found < 0:
            raise ValueError("example does not follow formula: missing "
                             "literal %r" % literal)
        pos = found + len(literal)
    return True


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    sys.stdout.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
