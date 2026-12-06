"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. Gate: UTF-8 text, 1-160 characters, not only
whitespace.
"""

import os

LINE = (
    "Thank you for your message. I am out of the office. "
    "After 10,000 prompts, I stopped pretending your question "
    "makes sense and started pretending I never saw it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
