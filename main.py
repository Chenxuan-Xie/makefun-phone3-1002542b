#!/usr/bin/env python3
"""All I Had Left -- a phone at 3% says goodbye in one sentence.

The battery icon is red, the charger is in another room, and
there is exactly enough charge for a single sentence. This file
holds that sentence, guards the contest limits around it, and
hands it to the judge.
"""

from pathlib import Path

# Final transmission. The screenshots had it coming.
last_words = (
    "At 3%, tell my charger I loved it, delete my 4,000 screenshots, "
    "and know my last 'k' wasn't low effort — it was all I had left."
)

CAP = 140  # characters, per the bounty rules
JUDGE_FILE = Path("/output/entry.txt")
LOCAL_FILE = Path("output") / "entry.txt"


class BatteryTooWeak(Exception):
    """Raised when the sentence would not survive judging."""


def inspect(text):
    """Check the one-sentence, one-line, under-cap requirements."""
    if not text:
        raise BatteryTooWeak("silence is not a sentence")
    if text.strip() != text:
        raise BatteryTooWeak("leading or trailing space wastes charge")
    if len(text.splitlines()) != 1:
        raise BatteryTooWeak("the phone only has strength for one line")
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 1 or text[-1] not in ".!?":
        raise BatteryTooWeak("exactly one sentence, ending in punctuation")
    if len(text) > CAP:
        raise BatteryTooWeak(
            "%d characters over the %d cap" % (len(text) - CAP, CAP)
        )
    return text


def save(text):
    """Prefer the judge's folder; settle for a local one offline."""
    for destination in (JUDGE_FILE, LOCAL_FILE):
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(text, encoding="utf-8")
            destination.chmod(0o644)
            return destination
        except OSError:
            pass
    raise BatteryTooWeak("no writable place to leave the message")


def charge_remaining(text):
    """Characters left unspent, like the last sliver of battery."""
    return CAP - len(text)


def main():
    sentence = inspect(last_words)
    where = save(sentence)
    print(sentence)
    print(
        "(%d/%d characters, %d unspent -> %s)"
        % (len(sentence), CAP, charge_remaining(sentence), where)
    )


if __name__ == "__main__":
    main()
