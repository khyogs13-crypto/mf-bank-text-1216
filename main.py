"""2 A.M. Bank Text: one line in the savings account's own voice.

The account narrates, because the account is the one who watched it
happen: a $47.20 karaoke mic at 2:03 a.m., then a $119 speaker one
minute later to do it justice. Rent is Friday, the balance is $4.16,
and the final beat is two words long.
"""

import os

# One original line: named owner, two timestamps, an outbid second
# purchase, an exact remaining balance, and a deadpan sting.
LINE = (
    "Mia, it's savings. 2:03 a.m.: $47.20 karaoke mic. "
    "2:04 a.m.: $119 speaker 'to do it justice.' "
    "Rent's Friday. I have $4.16. Encore denied."
)

# The gate: UTF-8 text of 1 to 179 characters, a single line.
MIN_CHARS = 1
MAX_CHARS = 179


def check_line(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-179")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # The joke needs its receipts: a clock time and an exact amount.
    if "a.m." not in line or "$" not in line:
        raise ValueError("entry must keep its 2 a.m. timestamp and amount")
    return line


def main() -> None:
    text = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
