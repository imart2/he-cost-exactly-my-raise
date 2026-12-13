"""Write one unsendable line to the boss to /output/entry.txt.

The moment is a raise refused for lack of budget, followed by a
consultant hired to report that the team is underpaid. The punch
is arithmetic: the consultant cost exactly the raise."""

import os

LINE = (
    "You said there was no budget for my raise, then hired a cons"
    "ultant to tell you we're underpaid. He cost exactly my raise."
)


def validate(line: str) -> str:
    """Hold the line to the gate and the brief.

    Gate: UTF-8 text of 1 to 200 characters, not only white space.
    Brief: exactly one line; the checks below pin the joke's moving
    parts so a careless edit cannot quietly break the punchline.
    """
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    assert line.startswith("You said there was no budget"), "open on the refusal"
    assert "consultant" in line, "the consultant is the exact moment"
    assert "underpaid" in line, "his verdict must indict the refusal"
    # The reversal is pricing: the money existed, it just went to
    # the man who announced there was none, so the last words must
    # name the raise he consumed.
    assert line.endswith("exactly my raise."), "the punch lands last"
    return line


def describe(line: str) -> str:
    """Summarise a checked line for a human reading the terminal.

    The summary never reaches the output file. It exists so a person
    running this by hand can see the shape of the line at a glance
    without opening anything.
    """
    words = len(line.split())
    return f"{words} words, {len(line)} characters"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).endswith("121 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
