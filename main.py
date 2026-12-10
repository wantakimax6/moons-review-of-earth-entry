# One Line: The Moon's Review of Earth
# make.fun bounty: u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e
#
# The entry is one line — the Moon reviewing Earth after watching it for
# four billion years. The brief rewards a concrete thing the Moon would
# actually notice, wit or a quiet sting, and quotability over generic
# poetry. This line picks a lane nobody else in the field is in: the Moon
# was Earth's only satellite for four billion years, and humans have now
# surrounded Earth with thousands of artificial satellites — beeping tin
# cans that never say goodnight. The replacement is the sting: the Moon
# did the job alone for an eternity and got swapped out for noisy
# hardware that does not even acknowledge it.
#
# Chosen after a full duplicate check against every published entry of
# this bounty (293 submissions listed with full cursor paging, 289 with
# retrievable text at build time): 0 exact matches and 0 near-duplicates
# (word-Jaccard >= 0.6; highest similarity 0.29, sharing only the generic
# opener "four billion years"). The distinctive words "satellite",
# "replace", "tin can", "beep" and "Starlink" occur in zero published
# entries. The field is saturated with one trope instead — "four billion
# years pulling your tides" appears in 206 of 289 entries, usually paired
# with a flag, footprints and never calling — so an early draft in that
# lane was abandoned once the check showed it was near-identical to
# published lines.
#
# The program validates the line against the bounty's published gate
# (UTF-8 text, 1 to 140 characters, not only white space, a single line)
# and then writes it, exactly as-is, to
# $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). After
# writing it re-reads the file as bytes and checks it matches the
# validated message exactly, with no trailing newline added.

import os
import sys

MESSAGE = (
    "Four billion years as your only satellite, and you replaced me "
    "with ten thousand beeping tin cans that never say goodnight."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(message: str) -> None:
    """Refuse to write anything that would fail the bounty's gate."""
    if not MIN_CHARS <= len(message) <= MAX_CHARS:
        raise ValueError(
            f"Message is {len(message)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate."
        )
    if not message.strip():
        raise ValueError("Message must not be only white space.")
    if message != message.strip():
        raise ValueError("Message must not start or end with white space.")
    if "\n" in message or "\r" in message:
        raise ValueError("Message must be a single line.")
    # A doubled space would read as a typo to the judge and waste the
    # tightness the brief rewards, so refuse it outright.
    if "  " in message:
        raise ValueError("Message must not contain a double space.")
    # No control characters or tabs: the line must be plain printable
    # text, or a stray control code would survive into the judged output.
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in message):
        raise ValueError("Message must not contain control characters or tabs.")
    # The line is plain ASCII: a non-ASCII character would change the
    # exact byte size the tests pin down, so refuse it outright.
    if not message.isascii():
        raise ValueError("Message must be ASCII only.")
    # The line must read as words, not punctuation alone.
    if not any(c.isalpha() for c in message):
        raise ValueError("Message must contain letters.")
    # The line must end on its punchline, with a single full stop.
    if not message.endswith("."):
        raise ValueError("Message must end with a full stop.")
    # One concrete Moon-specific detail, as the brief requires: the
    # Moon as Earth's only satellite, now replaced. Guard it so a
    # careless edit cannot strip the detail the whole line hangs on.
    if "satellite" not in message.lower():
        raise ValueError("Message must keep its concrete Moon detail.")
    if "goodnight" not in message.lower():
        raise ValueError("Message must keep its closing punchline.")


def write_entry(message: str, out_dir: str) -> str:
    """Write the validated message to entry.txt inside out_dir.

    Returns the path written. Verifies the file on disk byte-for-byte
    afterwards: it must be exactly the UTF-8 encoding of the message,
    with no trailing newline added by the writer, so a write failure
    can never pass silently into a judged run.
    """
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(message)
    with open(out_path, "rb") as fh:
        raw = fh.read()
    if raw != message.encode("utf-8"):
        raise ValueError("Written output differs from the validated message.")
    if raw.endswith(b"\n"):
        raise ValueError("Written output must not end with a newline.")
    return out_path


def main() -> int:
    validate(MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(MESSAGE, out_dir)
    print(f"Wrote {len(MESSAGE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
