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

Revision round (re-reading the judge brief: practicality first, then
specificity, reusability, craft). Candidate 6 has three weaknesses a
copy chief would mark down:

* "[Name]," up front is the classic mail-merge tell; a busy stranger
  reads a first name in a subject line as automation, not attention,
  and it spends the most glanceable characters on the least specific
  slot. The homework signal should lead instead.
* "at [Company]" locates the flaw only to company level. Naming the
  exact page ("on Northwind's pricing page") is one more verifiable
  fact the sender could only know by looking -- specificity the judge
  can see, at the cost of narrowing the formula to web-surface offers
  (still any recipient, and most agency/SaaS/dev offers).
* "fixable in 10 minutes?" is ambiguous -- fixable by whom, and is the
  ten minutes a promise? It also never says what opening buys. A
  permission close ("send the 2-min fix?") names the offer, prices
  the reader's effort, and asks for a one-word yes.

New variants tested against candidate 6 (subject chars / entry words):
  A candidate 6 as shipped ............ 67 / 23
  B "Found [counted flaw] on [Company]'s [page] -- send the [time] fix?"
    .................................... 74 / 27  ("Found" wastes 6 chars)
  C "[counted flaw] on [Company]'s [page] -- send the [time] fix?"
    .................................... 68 / 25  (flaw first, pinpointed)
  D "[counted flaw] at [Company]: I recorded a [time] walkthrough"
    .................................... 72 / 22  (proof of effort, but a
    recording per prospect is heavy for a team to reuse, and no ask)
  E "Quick check: is [flaw] at [Company] intentional?"
    .................................... 65 / 18  (snark risk, no offer,
    and is/are breaks when the filled flaw is plural -- craft flaw)
  F "Saw [trigger] -- one idea for [Company]'s [page]?"
    .................................... 63 / 21  ("one idea" is the vague
    claim specificity punishes; no counted fact)

Winner of the revision: C. Same four obvious slots, but every slot now
forces a checkable fact (a counted flaw, the company, the exact page,
a priced fix), the example front-loads the flaw for a one-glance read,
and the close is an offer plus permission instead of an ambiguous
claim. The CANDIDATES table and score() below encode this rubric so
the choice is reproducible, not asserted: glanceable subject length,
3-4 slots, a digit in the example, a pinpointed location, a permission
ask, and penalties for a name token or a percentage/dollar promise.
"""

import os
import re
import sys

MAX_CHARS = 280
MAX_WORDS = 40  # task: under 40 words total
MAX_SUBJECT_CHARS = 72  # example must read at a glance, untruncated

# Revision-round finalists (see docstring). The shipped entry is the
# highest scorer under score(), so the pick is checked, not hard-coded.
CANDIDATES = (
    ("A name-first, vague close",
     "[Name], [observable flaw] at [Company] — fixable in [time]?",
     "Maya, 3 broken checkout links at Northwind — fixable in 10 minutes?"),
    ("B found-first, pinpointed, permission close",
     "Found [counted flaw] on [Company]'s [page] — send the [time] fix?",
     "Found 3 dead Buy buttons on Northwind's pricing page — send the 2-min fix?"),
    ("C flaw-first, pinpointed, permission close",
     "[counted flaw] on [Company]'s [page] — send the [time] fix?",
     "3 dead Buy buttons on Northwind's pricing page — send the 2-min fix?"),
    ("D recorded-walkthrough proof",
     "[counted flaw] at [Company]: I recorded a [time] walkthrough",
     "3 broken checkout links at Northwind: I recorded a 90-second walkthrough"),
    ("E intentional?",
     "Quick check: is [flaw] at [Company] intentional?",
     "Quick check: are Northwind's 3 broken checkout links intentional?"),
    ("F trigger plus vague idea",
     "Saw [trigger] — one idea for [Company]'s [page]?",
     "Saw your Austin launch — one idea for Northwind's pricing page?"),
)


def score(formula, example):
    """Rubric mirroring the judge brief, in its priority order.

    Practicality: glanceable subject, permission ask, no spam tells.
    Specificity: counted flaw (a digit), pinpointed location.
    Reusability: 3-4 obvious slots. Craft is enforced by validate().
    """
    points = 0
    if len(example) <= MAX_SUBJECT_CHARS:
        points += 2  # practicality: readable before truncation
    if "send the" in formula or "want the" in formula:
        points += 2  # practicality: named offer + permission close
    if "[Name]" in formula:
        points -= 2  # practicality: mail-merge tell in a subject line
    if "%" in example or "$" in example:
        points -= 2  # specificity faked by an invented figure
    if any(ch.isdigit() for ch in example):
        points += 2  # specificity: a counted, checkable fact
    if "'s [" in formula:
        points += 2  # specificity: pinpointed place, not just company
    slots = len(re.findall(r"\[[^\[\]]+\]", formula))
    if 3 <= slots <= 4:
        points += 1  # reusability: few, obvious slots
    return points


def pick_winner(candidates=CANDIDATES):
    """Return (name, formula, example) of the best valid candidate."""
    best = None
    for name, formula, example in candidates:
        entry = "Formula: " + formula + "\nExample: " + example + "\n"
        try:
            validate(entry)
        except ValueError:
            continue  # e.g. E: filled example breaks the literal frame
        ranked = (score(formula, example), -len(example))
        if best is None or ranked > best[0]:
            best = (ranked, name, formula, example)
    if best is None:
        raise ValueError("no candidate passes validation")
    return best[1], best[2], best[3]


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
    if not 3 <= len(slots) <= 4:
        raise ValueError("formula needs 3-4 fill-in slots (few enough to "
                         "reuse), got %d" % len(slots))
    if "[" in example or "]" in example:
        raise ValueError("example must be filled in, no placeholders left")
    if len(example) > MAX_SUBJECT_CHARS:
        raise ValueError("example subject is %d chars, over the %d-char "
                         "glance limit" % (len(example), MAX_SUBJECT_CHARS))
    if not any(ch.isdigit() for ch in example):
        raise ValueError("example needs a counted fact (a digit), not a "
                         "vague claim")
    if "%" in example or "$" in example:
        raise ValueError("example must not promise an invented %/$ figure")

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


WINNER_NAME, FORMULA, EXAMPLE = pick_winner()
ENTRY = "Formula: " + FORMULA + "\nExample: " + EXAMPLE + "\n"


def run_self_tests():
    """Negative tests: every malformed entry must be rejected."""
    bad = {
        "empty": "",
        "too_long_chars": "Formula: [a] [b] [c]\nExample: " + "x" * 300 + "\n",
        "too_many_words": "Formula: [a] [b] [c]\nExample: "
                          + " ".join(["word"] * 40) + "\n",
        "too_few_slots": "Formula: [flaw] at [Company]?\n"
                         "Example: 3 dead links at Northwind?\n",
        "too_many_slots": "Formula: [a] [b] [c] [d] [e]\n"
                          "Example: 1 2 3 4 5\n",
        "placeholder_in_example": "Formula: [a] on [Company]'s [page]?\n"
                                  "Example: 3 dead links on [Company]'s page?\n",
        "example_off_formula": "Formula: [a] on [Company]'s [page] — send the [time] fix?\n"
                               "Example: 3 dead links at Northwind, want help?\n",
        "one_line": "Formula: [a] [b] [c] only\n",
        "subject_too_long": "Formula: [a] on [Company]'s [page] — send the [time] fix?\n"
                            "Example: 3 dead Buy buttons on Northwind's very long "
                            "pricing page — send the 2-min fix?\n",
        "no_counted_fact": "Formula: [flaw] on [Company]'s [page] — send the [time] fix?\n"
                           "Example: dead Buy buttons on Northwind's pricing page "
                           "— send the quick fix?\n",
        "invented_figure": "Formula: [flaw] on [Company]'s [page] — send the [time] fix?\n"
                           "Example: 3 dead buttons (-30%) on Northwind's page "
                           "— send the 2-min fix?\n",
    }
    for label, text in bad.items():
        try:
            validate(text)
        except ValueError as exc:
            print("reject %-22s %s" % (label, exc))
        else:
            raise AssertionError("negative test %r was accepted" % label)
    assert validate(ENTRY)
    for name, formula, example in CANDIDATES:
        entry = "Formula: " + formula + "\nExample: " + example + "\n"
        try:
            validate(entry)
            verdict = "score=%d" % score(formula, example)
        except ValueError as exc:
            verdict = "invalid: %s" % exc
        print("candidate %-42s %s" % (name, verdict))
    print("winner:", WINNER_NAME)
    print("entry: %d chars, %d words, subject %d chars"
          % (len(ENTRY), len(ENTRY.split()), len(EXAMPLE)))
    print(ENTRY, end="")
    return 0


def main():
    if "--self-test" in sys.argv[1:]:
        return run_self_tests()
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
