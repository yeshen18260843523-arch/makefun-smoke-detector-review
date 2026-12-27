"""A one-line restaurant review filed from the kitchen ceiling.

The critic is the smoke detector: it watched dinner happen, smelled
every stage of the disaster, and delivered its verdict at full volume
before the pan had even finished confessing.
"""

import os

CEILING_CRITIC_VERDICT = (
    "Zero stars: the chef called it 'blackened,' but I was screaming "
    "before the garlic even had a chance to confess."
)


def sound_the_alarm_review() -> str:
    """Return the detector's scathing, single-line verdict."""
    return CEILING_CRITIC_VERDICT


def publish_from_the_ceiling() -> None:
    review_text = sound_the_alarm_review()
    assert "\n" not in review_text and len(review_text) <= 160, (
        "ceiling critic must keep the review to one short line"
    )
    print(review_text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(review_text + "\n")
    except OSError:
        # A review shouted from the ceiling still counts when the
        # output folder is not writable in this environment.
        pass


if __name__ == "__main__":
    publish_from_the_ceiling()
