"""Cold-email subject line formula entry.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt. The formula forces five concrete slots -- the
recipient's name, their company, a recent trigger event, a metric
result, and a timeframe -- so any outreach team can refill it for a
different recipient or offer without rewriting the structure. The
example follows the formula word for word: a named person, a hiring
trigger anyone can verify, a specific percentage gain, and a short
window, phrased as a question a busy stranger can judge at a glance.
"""

import os

FORMULA = (
    "[Name], saw [company] [trigger] "
    "\u2014 want [metric result] in [timeframe]?"
)

EXAMPLE = (
    "Maya, saw Acme hiring 12 SDRs "
    "\u2014 want 31% more replies in 30 days?"
)

ENTRY = f"Formula: {FORMULA} Example: {EXAMPLE}"


def validate(entry: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > 280:
        raise ValueError(f"entry is {len(entry)} chars, over the 280 cap")
    if len(entry.split()) >= 40:
        raise ValueError(f"entry is {len(entry.split())} words, not under 40")
    for slot in ("[Name]", "[company]", "[trigger]",
                 "[metric result]", "[timeframe]"):
        if slot not in entry:
            raise ValueError(f"formula is missing the {slot} slot")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
