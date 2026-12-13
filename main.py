"""Emit the message that stays in the drafts folder forever.

A raise was refused because the budget supposedly did not exist.
Weeks later a consultant was paid to announce the team is underpaid.
The fee for that announcement matches the refused raise, which is
the entire accusation this little program writes out.
"""

import os

MESSAGE = (
    "You said there was no budget for my raise, then hired a "
    "consultant to tell you we're underpaid. He cost exactly my raise."
)

MAX_CHARS = 200


def check_message(text: str) -> str:
    """Guard the gate rules and the shape of the joke.

    The gate wants UTF-8 text between 1 and 200 characters and not
    only white space. The brief wants a single line spoken straight
    at the boss, so the refusal must open it, the consultant must
    appear in the middle, and the pricing must close it.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("message length outside the gate")
    if "\n" in text or "\r" in text:
        raise ValueError("message must stay on one line")
    if text != text.strip() or not text.strip():
        raise ValueError("message must not be padded or blank")
    if not text.startswith("You said there was no budget"):
        raise ValueError("the refusal has to open the line")
    if "consultant" not in text:
        raise ValueError("the consultant is the exact moment")
    if "underpaid" not in text:
        raise ValueError("his verdict has to indict the refusal")
    if not text.endswith("exactly my raise."):
        raise ValueError("the invoice has to land last")
    return text


def shape(text: str) -> str:
    """Describe the checked message without quoting it.

    Terminals and logs stay clean, while a broken edit still shows
    up immediately as a shape that no longer matches expectation.
    """
    return f"{len(text.split())} words across {len(text)} characters"


def main() -> None:
    checked = check_message(MESSAGE)
    # Twenty-three words: refusal, consultant, verdict, invoice.
    # Anything longer would explain the joke instead of sending it.
    assert shape(checked) == "23 words across 121 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")


if __name__ == "__main__":
    main()
