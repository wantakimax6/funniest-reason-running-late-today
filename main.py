"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single standalone excuse to the grader's output file.
The gate requires UTF-8 text of 1 to 200 characters, not only
white space, so the line is validated before it is written.
"""

import os
from pathlib import Path

# The excuse: it has to land on first read with no setup, so the
# escalation (instinct queue -> raffle -> ham -> speech) is packed
# into one sentence and the punchline is saved for the end.
LINE = (
    "Sorry I'm late — I joined a queue with no sign out of pure "
    "instinct, and by the front I'd entered a raffle, won a ham, "
    "and given a short speech."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows 1-{MAX_CHARS}"
        )
    # Round-trip through UTF-8 so an unencodable character fails
    # here, loudly, instead of in the grader's sandbox.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> Path:
    """Resolve where entry.txt belongs without touching the repo.

    The grader mounts the repository read-only and reads
    /output/entry.txt; MAKEFUN_OUTPUT_DIR overrides that directory
    for local verification runs.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    # Read back byte-for-byte: a truncated or re-encoded write must
    # fail here rather than reach the grader as a different entry.
    written = path.read_bytes()
    if written != (text + "\n").encode("utf-8"):
        raise ValueError("entry.txt read-back does not match the entry")
    if validate(written.decode("utf-8").rstrip("\n")) != text:
        raise ValueError("entry.txt failed re-validation after writing")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
