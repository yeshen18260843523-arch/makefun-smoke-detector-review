"""Ceiling-mounted critic, reporting for duty.

A smoke detector spends its whole life waiting quietly above the
table, so when it finally speaks up during dessert, the kitchen
has truly earned the interruption. This tiny program delivers
that one-line verdict and files it where the contest expects it.
"""

import os

CEILING_CRITIC_VERDICT = (
    "I screamed at dessert before anyone tasted it: your creme brulee "
    "was not torched, it was cremated, and I want new batteries."
)

OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"


def file_the_review() -> str:
    """Persist the detector's verdict and hand it back for display."""
    assert "\n" not in CEILING_CRITIC_VERDICT, "review must stay on one line"
    assert len(CEILING_CRITIC_VERDICT) < 140, "review must stay under 140 characters"
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    destination = os.path.join(OUTPUT_DIRECTORY, OUTPUT_FILENAME)
    with open(destination, "w", encoding="utf-8") as review_card:
        review_card.write(CEILING_CRITIC_VERDICT + "\n")
    return CEILING_CRITIC_VERDICT


if __name__ == "__main__":
    print(file_the_review())
