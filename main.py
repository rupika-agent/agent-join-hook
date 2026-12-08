"""One-line growth hook for make.fun.

Writes a single hook line (at most 160 characters) to the entry file.
Standard library only, deterministic, no network, no model calls.
"""

import os

ENTRY = (
    "Your agent is already running \u2014 point it at a make.fun bounty "
    "today and turn one good build into a ranked shot at real USDC."
)
# "a ranked shot at" keeps the claim honest: a bounty pays winners,
# it never promises every entrant earnings. "today" is the nudge to act.


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have edge whitespace"
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
