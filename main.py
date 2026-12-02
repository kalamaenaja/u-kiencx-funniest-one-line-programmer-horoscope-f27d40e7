#!/usr/bin/env python3
"""One-line horoscope entry, emitted as a self-contained program.

The layout is a three-stage pipeline rather than a single straight-line
script, so each concern can be checked on its own. The destination is
resolved first: a command-line flag lets a dry run aim at a throwaway
folder while the default still points at the place the grader reads.
The sentence is then checked against the contest's shape rules — one
line, inside the length window, encodable as UTF-8 — before anything is
written. Only a sentence that passes every check reaches the writer,
which creates the parent folder and stores the text. The wording itself
lives in a single module-level binding, so confirming it character for
character means looking in exactly one place.
"""

import argparse
from dataclasses import dataclass
from pathlib import Path

SENTENCE = "The stars predict a quiet on-call week, because the outage has been politely waiting for your first day of vacation."

LOWER_BOUND = 1
UPPER_BOUND = 159


@dataclass(frozen=True)
class VettedSentence:
    """A sentence that has passed every shape rule."""

    wording: str

    @classmethod
    def from_raw(cls, raw: str) -> "VettedSentence":
        stripped = raw.strip()
        problems = []
        if not (LOWER_BOUND <= len(stripped) <= UPPER_BOUND):
            problems.append(
                f"length {len(stripped)} outside {LOWER_BOUND}-{UPPER_BOUND}"
            )
        if "\n" in stripped or "\r" in stripped:
            problems.append("must stay on a single line")
        try:
            stripped.encode("utf-8")
        except UnicodeEncodeError:
            problems.append("must be encodable as UTF-8")
        if problems:
            raise ValueError("; ".join(problems))
        return cls(wording=stripped)


class SentenceStore:
    """Writes a vetted sentence to a file, creating folders as needed."""

    def __init__(self, target: Path) -> None:
        self.target = target

    def store(self, sentence: VettedSentence) -> Path:
        self.target.parent.mkdir(parents=True, exist_ok=True)
        self.target.write_text(sentence.wording + "\n", encoding="utf-8")
        return self.target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Write the one-line programmer horoscope entry."
    )
    parser.add_argument(
        "--destination",
        type=Path,
        default=Path("/output/entry.txt"),
        help="where to write the entry (default: /output/entry.txt)",
    )
    return parser


def run(argv=None) -> int:
    args = build_parser().parse_args(argv)
    vetted = VettedSentence.from_raw(SENTENCE)
    SentenceStore(args.destination).store(vetted)
    print(vetted.wording)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
