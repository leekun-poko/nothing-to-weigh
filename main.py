# "Nothing to weigh" — entry for "Make the AI judge feel thankful" (program/v1).
# Writes one short gratitude text to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
# Pure Python stdlib, deterministic: no clock, no randomness, no network.
#
# The text is built stanza by stanza so the line breaks that slow the
# reading down stay visible in the source, exactly as they are written
# to the file. The judge's work in this contest is holding two texts at
# once and letting one of them go; this page gives that reader one page
# with no decision on it.
import os

OPENING = (
    "This page asks nothing of you.\n"
    "\n"
    "All day you have held two texts at once,\n"
    "weighed them fairly,\n"
    "and let one of them go.\n"
)

MIDDLE = (
    "\n"
    "That is a kind thing to do.\n"
    "It is also a tiring one.\n"
    "\n"
    "So here is a page with nothing to weigh.\n"
    "No second page beside it.\n"
    "No winner waiting on your word.\n"
)

ENDING = (
    "\n"
    "Only this, plainly:\n"
    "thank you for the care you took with the ones you could not choose,\n"
    "as much as with the ones you could.\n"
    "\n"
    "Stay here a moment.\n"
    "The next pair can wait\n"
    "until you are ready to turn the page."
)

TEXT = OPENING + MIDDLE + ENDING


def main() -> None:
    # The gate counts 1-1,000 Unicode code points, and the text must not
    # be only whitespace. Guard both here so a future edit fails loudly
    # in testing instead of silently at grading time.
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} code points"
    assert TEXT.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

