"""Name the final boss: emit the chosen boss name to entry.txt.

The entry text is a fixed two-word boss name. This module builds it
from its two words, verifies it against the competition gate
(1 to 60 characters, 1 to 3 words) before writing anything, and then
writes it deterministically to entry.txt inside the output directory.

Standard library only. No network access. No randomness. Running the
module twice produces byte-identical output.
"""

import os
import sys


# The two words of the boss name, kept as separate pieces so the
# assembled name is built deliberately rather than pasted whole.
_FIRST_WORD = "Starved"
_SECOND_WORD = "Sun"

# Competition gate limits for the entry text.
_MAX_CHARS = 60
_MIN_CHARS = 1
_MAX_WORDS = 3
_MIN_WORDS = 1

# Fallback output directory when MAKEFUN_OUTPUT_DIR is not set.
_DEFAULT_OUTPUT_DIR = "/output"

# Name of the file the harness reads.
_ENTRY_FILENAME = "entry.txt"


def _join_words(words):
    """Join the name words with a single space each, no extra spacing."""
    return " ".join(words)


def _count_words(text):
    """Count words the plain way: split on whitespace, drop empties."""
    return len([piece for piece in text.split() if piece])


def _word_problems(text):
    """Check the word-level rules of the gate for the entry text.

    Returns a list of problems; an empty list means the words pass.
    Kept apart from the length checks so each rule group is readable
    on its own and testable in isolation.
    """
    problems = []
    word_total = _count_words(text)
    if not (_MIN_WORDS <= word_total <= _MAX_WORDS):
        problems.append(
            "word count %d outside %d-%d words" % (word_total, _MIN_WORDS, _MAX_WORDS)
        )
    if "  " in text:
        problems.append("double space inside the name")
    for piece in text.split():
        if not piece.isalpha():
            problems.append("word %r is not plain letters" % piece)
    return problems


def _gate_ok(text):
    """Check the entry text against every part of the gate.

    Returns a list of problems; an empty list means the text passes.
    Length rules live here, word rules live in _word_problems.
    """
    problems = []
    if not (_MIN_CHARS <= len(text) <= _MAX_CHARS):
        problems.append(
            "length %d outside %d-%d chars" % (len(text), _MIN_CHARS, _MAX_CHARS)
        )
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if any(ord(char) < 32 for char in text):
        problems.append("control character inside the name")
    problems.extend(_word_problems(text))
    return problems


def _boss_name():
    """Assemble the fixed boss name from its two words."""
    return _join_words([_FIRST_WORD, _SECOND_WORD])


def _output_dir():
    """Resolve where entry.txt goes.

    Honours MAKEFUN_OUTPUT_DIR when it is set to a non-empty value,
    otherwise falls back to /output.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if chosen.strip():
        return chosen
    return _DEFAULT_OUTPUT_DIR


def _write_entry(directory, text):
    """Write the entry text to entry.txt inside directory.

    Creates the directory when it is missing. Writes plain UTF-8
    text with no trailing newline, so the file holds exactly the
    entry text and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, _ENTRY_FILENAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return target


def main():
    """Build the boss name, gate-check it, then write it out."""
    name = _boss_name()
    problems = _gate_ok(name)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    target = _write_entry(_output_dir(), name)
    print("wrote %r to %s" % (name, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
