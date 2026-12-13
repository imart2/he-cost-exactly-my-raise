"""Emit the message that stays in the drafts folder forever.

Revision after round 1 (348/4,263, paid 3): the first line was neat
arithmetic the reader had to finish, with no scene and no consequence
still moving after the last word. The tournament winner opens on the
familiar euphemism of training a replacement "for coverage", confesses
to handing over a folder of denied decisions, and closes on a threat
that is still travelling: he starts Monday.
"""

import os

MESSAGE = (
    "You asked me to train my replacement 'for coverage,' so I gave "
    "him the 38-page handover and a folder called 'Decisions You "
    "Denied.' He starts Monday."
)

MAX_CHARS = 200


def check_message(text: str) -> str:
    """Guard the gate rules and the shape of the joke.

    The gate wants UTF-8 text between 1 and 200 characters and not
    only white space. The brief wants a single line spoken straight
    at the boss: the coverage request opens it, the named folder is
    the confession in the middle, and Monday closes it.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("message length outside the gate")
    if "\n" in text or "\r" in text:
        raise ValueError("message must stay on one line")
    if text != text.strip() or not text.strip():
        raise ValueError("message must not be padded or blank")
    if not text.startswith("You asked me to train my replacement"):
        raise ValueError("the coverage request has to open the line")
    if "38-page handover" not in text:
        raise ValueError("the handover size proves it was deliberate")
    if "Decisions You Denied" not in text:
        raise ValueError("the folder name is the confession")
    if not text.endswith("He starts Monday."):
        raise ValueError("the consequence has to land last")
    return text


def shape(text: str) -> str:
    """Describe the checked message without quoting it.

    Terminals and logs stay clean, while a broken edit still shows
    up immediately as a shape that no longer matches expectation.
    """
    return f"{len(text.split())} words across {len(text)} characters"


def main() -> None:
    checked = check_message(MESSAGE)
    # Twenty-six words: coverage, handover, folder, Monday.
    assert shape(checked) == "26 words across 149 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")


if __name__ == "__main__":
    main()
