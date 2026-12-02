"""Late Line, Big Laugh — a make.fun program/v1 entry.

Running this script writes one original one-liner about showing up
late and still landing the biggest laugh — the joke is that the
latecomer, not the joke itself, is the punchline. The line never
changes, so every run writes the same file. It is 133 characters long, inside the
competition's 1-160 character gate, and it fits on a single line.
"""

import os

LATE_LINE = (
    "I arrived two hours late, missed the whole joke, and still got "
    "the biggest laugh \u2014 turns out my entrance was the punchline all along."
)

FLOOR = 1
CEILING = 160


def punchline():
    """Hand back the late line this entry submits."""
    return LATE_LINE


def gate_failures(text):
    """Collect every rule the text breaks, or an empty list when it passes."""
    failures = []
    if not isinstance(text, str):
        return ["the entry is not text"]
    if not text.strip():
        failures.append("the entry is blank")
    if "\n" in text or "\r" in text:
        failures.append("the entry runs over more than one line")
    size = len(text)
    if size < FLOOR or size > CEILING:
        failures.append(
            "the entry is %d characters; the gate allows %d-%d"
            % (size, FLOOR, CEILING)
        )
    return failures


def entry_destination():
    """Find the file the harness grades."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def publish():
    """Gate the line, write it with no trailing newline, and verify the write."""
    text = punchline()
    failures = gate_failures(text)
    if failures:
        raise ValueError("; ".join(failures))
    target = entry_destination()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, encoding="utf-8") as handle:
        stored = handle.read()
    if stored != text:
        raise ValueError("what landed on disk is not the line")
    print("Wrote %d characters to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(publish())
