"""Name the Final Boss - make.fun entry, variant 4.

Writes one original final boss name to entry.txt.

The name is "Starved Sun": the boss is not a person with a
title, not a multitude, and not a parent of anything. It is
a sun that hungers. A starved sun has already eaten its own
light and comes for the world's next. Two words, spoken aloud
they land like a verdict: the hard consonants of "starved"
against the open vowel of "sun". Scale (a sun, not a soldier),
menace (starved, it will feed), and a threat that needs no
explanation, because everyone knows what a hungry sun does
to everything beneath it.

Deliberately unlike variant 1 ("Vaelith the Debtkeeper"):
no invented personal name, no "the + occupation" title, no
debt or keeper imagery. Deliberately unlike variant 2
("The Hollow Choir"): no article, no collective, no choral
or void imagery. Deliberately unlike variant 3
("Mother of Ruin"): no kinship, no "X of Y" structure, no
ruin or birth imagery. A singular cosmic body, named by
what it lacks, instead of a person, a crowd, or a mother.
"""

import os

BOSS_NAME = "Starved Sun"


def main() -> None:
    # Enforce the kit gate ourselves before writing: 1-60 chars,
    # 1-3 words, not only whitespace. Fail loudly instead of
    # silently producing an entry the sealed scorer would reject.
    words = BOSS_NAME.split()
    if not 1 <= len(BOSS_NAME) <= 60 or not 1 <= len(words) <= 3:
        raise ValueError(f"boss name fails the kit gate: {BOSS_NAME!r}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
