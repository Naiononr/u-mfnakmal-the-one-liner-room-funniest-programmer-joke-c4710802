#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

Writes a single one-line programmer joke to /output/entry.txt.
Deterministic, offline, no secrets, no network: the whole entry is
this file plus the joke it carries.
"""

import os

JOKE = "My code worked on the first try, so I spent the rest of the day figuring out what I broke."


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 140 characters, one line, not only white space.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
