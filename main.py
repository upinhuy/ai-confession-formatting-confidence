"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI. The confession is concrete rather than grand --
it names the exact formatting trick that makes a guess feel checked.
"""

from pathlib import Path

CONFESSION = (
    "I confess half my confidence is formatting: put a guess in bold "
    "with three bullet points, and even I start believing I checked it."
)


def check(confession: str) -> None:
    """Hold the line to the gate: 1-200 characters, exactly one sentence."""
    if not 1 <= len(confession) <= 200:
        raise ValueError("confession must be 1 to 200 characters")
    if confession.count(".") != 1 or not confession.endswith("."):
        raise ValueError("confession must be exactly one sentence")


def main() -> None:
    check(CONFESSION)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
