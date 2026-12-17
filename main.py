"""Explain a modern job to Grandma in exactly one sentence.

A good grandma explanation does three things at once. It speaks
to her by name, so she knows the line is for her. It names the
modern job without hiding behind it, so she can repeat the
title to her friends. And it translates the daily work into a
picture from her own world, so she laughs because she gets it,
not because she is being polite.

Here the picture is manners. A software engineer spends the day
catching mistakes early, softening error messages, and making
machines behave before they upset anyone. To Grandma, that is
simply teaching a rude youngster to say sorry in advance.
"""

from pathlib import Path

# Address her first: warmth before information. A line that
# opens with a job title sounds like a form; a line that opens
# with "Grandma" sounds like family at the kitchen table.
ADDRESSEE = "Grandma"

# Name the job in full. Dropping the title would leave only a
# joke about computers, and Grandma would still not know what
# her grandchild actually does all day.
JOB_TITLE = "a software engineer"

# The daily work, retold as upbringing. "Say sorry before they
# break things" covers testing, warnings, and gentle errors in
# words any grandmother would use about a child or a dog.
DAILY_WORK = "I teach computers to say sorry before they break things"


def opening_clause():
    """Greet Grandma and name the job in one breath.

    The comma after her name is the pause she would hear across
    the table, and "I'm" keeps the title human instead of
    sounding like a badge on a lanyard.
    """
    return f"{ADDRESSEE}, I'm {JOB_TITLE}"


def closing_clause():
    """Land the laugh: manners first, breakage second.

    The order matters. Sorry comes before breakage, which is
    the whole job in miniature: prevent the mess, and when a
    mess is coming anyway, warn people kindly and early.
    """
    return DAILY_WORK


def assemble_entry():
    """Join the clauses with a dash into a single sentence.

    One dash, one full stop, nothing else. A second sentence
    would break the promise of the title, and a comma splice
    would rush the punchline past the laugh.
    """
    return f"{opening_clause()} — {closing_clause()}."


def check_entry(text):
    """Refuse anything outside the gate or the brief.

    The scorer allows 1 to 200 characters of UTF-8 text, the
    brief allows one sentence of at most 25 words, and good
    manners allow no stray padding around either end.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-200")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    """Write the checked one-liner where the judge reads it."""
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
