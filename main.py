"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence to /output/entry.txt explaining a modern job
(penetration tester / ethical hacker) so a grandma both understands
it and laughs: a burglar who leaves a note and gets thanked.
"""

import os

ENTRY = (
    "Grandma, companies pay me to break into computers before the "
    "bad guys do — I'm a burglar, but I leave a note and get thanked."
)


def validate(entry: str) -> None:
    """Enforce the competition gate before writing anything.

    Gate: UTF-8 text of 1-200 characters, not only whitespace.
    Brief: exactly one sentence, at most 25 words, on one line.
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars, gate is 1-200"
    words = entry.split()
    assert len(words) <= 25, f"entry is {len(words)} words, brief allows 25 max"
    assert entry.endswith("."), "the one sentence must end with a full stop"
    assert entry.count(".") == 1, "entry must be a single sentence"
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
