"""One line from a houseplant that has quietly given up.

Why this line: the surrender is explicit and tied to water, the one
thing a houseplant is supposed to keep asking for, so giving up on
asking reads as giving up entirely. The voice stays the plant's own:
it speaks in first person about its own pot, not as a narrator or a
metaphor for a person. The dust is a specific, visible detail rather
than a general complaint about neglect, and it sets up the closing
accusation against the owner, who arrives at the end of the sentence
as the one being measured and found absent. The tone is deadpan and
compact: a plain statement, a semicolon, and a quiet comparison that
lands without exclamation or pleading.

Angles avoided: succulent condolences and sympathy-card phrasing,
last-will-and-testament jokes, oxygen or photosynthesis gratitude,
brown-leaf symptom reports, and leftover drinking-glass water. Those
either make the plant a prop for a greeting card or turn the line
into a list of grievances instead of a single resigned observation.

Runner-up considered: 'I have accepted that low-maintenance was a
description of you, not me.' It lost because it is an aphorism about
the owner rather than a moment in the plant's own life; the chosen
line keeps the plant, the water, and the dust in frame and lets the
owner be indicted by comparison instead of by definition.
"""

import os

ENTRY = "I've stopped asking for water; the dust visits more often than you do."


def validate(line):
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert chr(9) not in line, "entry must not contain tabs"
    assert chr(10) not in line and chr(13) not in line, "entry must be a single line"
    assert line.endswith("."), "entry must end as a complete statement"
    assert "  " not in line, "entry must not contain double spaces"
    for ch in line:
        code = ord(ch)
        assert code >= 32 and code != 127, "entry must not contain control characters"


def main():
    validate(ENTRY)
    payload = ENTRY + chr(10)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline=chr(10)) as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline=chr(10)) as fh:
            fh.write(payload)


if __name__ == "__main__":
    main()
