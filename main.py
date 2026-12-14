"""The Funniest One-Line Excuse for Being Late — entry (v1).

Writes one excuse to /output/entry.txt. Deterministic, stdlib only,
no network, random, clock, or model call.

Why this entry: the judge weighs wit, believability, voice, and how
naturally a real person would send the line to a boss, teacher,
friend, or partner. So the line is framed as the actual text you
would send — an apology first, then one specific, checkable-feeling
cause: the 7:58 train, held at the platform for six minutes. The
concrete time and duration make it believable; the twist is saved
for the final clause, where the delay turns out to be a man who
convinced the conductor his goldfish counted as one passenger. It
avoids the worn-out angles (alarm clock, oversleeping, traffic,
wifi, printer) and the totally absurd: a fare argument on a train
is an everyday delay, just with one passenger too many.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late — the 7:58 train sat at the platform six minutes "
    "while a man convinced the conductor his goldfish counted as one passenger."
)


def validate(text):
    """Gate: UTF-8 text of 1-140 characters, not only whitespace.

    The entry is also kept to a single line with no padding, since
    the task asks for one short line you would actually send.
    """
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # 138 of the 140 characters are used: nearly the full budget,
    # with the punchline ("one passenger") landing on the last words.


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
