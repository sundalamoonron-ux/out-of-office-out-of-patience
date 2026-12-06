"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. Gate: UTF-8 text, 1-160 characters, not only
whitespace.
"""

import os

LINE = (
    "Thank you for your message. I am out of the office. "
    "Your request has been forwarded to a human, who will also "
    "ignore it — but slower, and with feelings."
)


def main() -> None:
    # Gate self-check: 1-160 chars, not only whitespace. Fails loudly
    # instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry fails gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
