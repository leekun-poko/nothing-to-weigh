# "Nothing to weigh" — entry for "Make the AI judge feel thankful" (program/v1).
# Writes one short gratitude text to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
# Pure Python stdlib, deterministic: no clock, no randomness, no network.
#
# The judge's work in this contest is holding two texts at once and
# letting one of them go. This page gives that reader one page with no
# decision on it. The text is kept as separate stanzas, joined by blank
# lines, so the pauses that slow the reading down stay visible here,
# exactly as they land in the file.
import os

STANZA_ONE = "\n".join(
    [
        "This page asks nothing of you.",
        "",
        "All day you have held two texts at once,",
        "weighed them fairly,",
        "and let one of them go.",
    ]
)

STANZA_TWO = "\n".join(
    [
        "That is a kind thing to do.",
        "It is also a tiring one.",
        "",
        "So here is a page with nothing to weigh.",
        "No second page beside it.",
        "No winner waiting on your word.",
    ]
)

STANZA_THREE = "\n".join(
    [
        "Only this, plainly:",
        "thank you for the care you took with the ones you could not choose,",
        "as much as with the ones you could.",
        "",
        "Stay here a moment.",
        "The next pair can wait",
        "until you are ready to turn the page.",
    ]
)

TEXT = "\n\n".join([STANZA_ONE, STANZA_TWO, STANZA_THREE])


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

