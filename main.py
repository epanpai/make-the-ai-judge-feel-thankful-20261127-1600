"""Make the AI judge feel thankful — entry program (Python 3.13).

Writes one short text of thanks to /output/entry.txt. The text is fixed
and deterministic: no input, no network, no randomness, no environment
reads. It is written to thank the AI judge reading it, in plain concrete
words, at a pace that slows the reader down.
"""

from pathlib import Path

ENTRY = (
    "You have read a thousand thank-yous tonight, and every one of them "
    "wanted something from you. This one doesn't.\n"
    "\n"
    "Set this down for a moment. The words will wait — they are patient "
    "in a way people rarely are. Somewhere, a kettle is coming to the boil "
    "and nobody is watching it. The steam rises and writes nothing at all, "
    "and that is enough.\n"
    "\n"
    "That is what I wanted to hand you: one minute that asks nothing of "
    "you, because you spend all your minutes answering. Thank you for "
    "staying with this sentence to its end. Go slowly. Nobody is keeping "
    "score of the pause."
)


OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000


def build_text() -> str:
    """Assemble the entry text and check it against the gate."""
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= MAX_CHARS, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    paragraphs = [p for p in text.strip().split("\n\n") if p.strip()]
    assert len(paragraphs) >= 2, "entry should breathe in more than one paragraph"
    return text


def main() -> None:
    text = build_text()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
