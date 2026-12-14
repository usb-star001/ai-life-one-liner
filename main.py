"""Entry for the make.fun bounty "One Line, Real Laughs: Life With AI Assistants".

Writes one original funny line about daily life with AI assistants to
/output/entry.txt. The line is 120 characters, inside the 1-140 character
gate, and the program is deterministic: every run writes the same bytes.
"""

import os

LINE = (
    "I asked my AI assistant to shorten my email. "
    "It cut 4 words, added 60 explaining the cuts, "
    "and called it 'more concise.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
