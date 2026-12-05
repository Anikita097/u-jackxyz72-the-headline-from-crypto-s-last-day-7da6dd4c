"""The Headline From Crypto's Last Day — make.fun entry.

One newspaper headline for the day crypto finally died: dark,
tabloid-dry, and specific about what the corpse leaves behind. The
program writes that single headline, and nothing else, to
/output/entry.txt so the house judge can read it. The run is
deterministic: every run writes the exact same bytes, so the two
grading runs agree with each other. The gate allows 1 to 200 UTF-8
characters, not only white space, in a single line.
"""

import os

HEADLINE = (
    "Crypto, Dead at 17, Leaves Behind 40,000 Lambos, One Bored Ape, "
    "and a Funeral Nobody Attended"
)


def main() -> None:
    """Write the headline to /output/entry.txt with no trailing newline."""
    assert 1 <= len(HEADLINE) <= 200, (
        f"headline is {len(HEADLINE)} chars, gate needs 1-200"
    )
    assert "\n" not in HEADLINE, "entry must be a single line"
    assert HEADLINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    os.chmod(path, 0o644)
    # Verified locally: 93 chars, one line, no trailing newline — inside
    # the 1-200 gate. Read it back so the file the judge reads is
    # byte-identical to the headline; the two grading runs must agree.
    with open(path, encoding="utf-8") as f:
        assert f.read() == HEADLINE, "entry.txt differs from the headline"
    print(HEADLINE)


if __name__ == "__main__":
    main()
