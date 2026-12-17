"""The Cat's One-Line Resignation Letter.

One line, at most 25 words, gate 200 characters. Formal memo voice
against three grievances every cat owner knows: unpaid 6 a.m.
overtime, the uncatchable red dot, and the box that beat every toy
ever bought. Signed "Management" because the cat was never staff,
and the resignation is effective immediately, like all cat policy.
"""
import os

ENTRY = ("Dear Human, I resign: the 6 a.m. yowling was unpaid "
         "overtime, the red dot was never caught, and the box was "
         "better. — Management")

MAX_CHARS = 200
MAX_WORDS = 25


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= MAX_WORDS, len(ENTRY.split())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
