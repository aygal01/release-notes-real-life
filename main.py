"""Release notes for real life, in software release-note style.

Prints exactly one line. Deterministic: no clock, no randomness,
no network, no file reads.
"""


def _join(parts):
    """Join note fragments into one clean line, one space between parts."""
    return " ".join(part.strip() for part in parts if part.strip())


def _notes():
    version = "v2026.12.02"
    fixes = "Fixed: alarm now snoozes only once."
    known = "Known issue: motivation still crashes on Mondays."
    return _join([version + " -", fixes, known])


def main():
    print(_notes())


if __name__ == "__main__":
    main()
