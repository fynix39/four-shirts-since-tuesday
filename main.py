"""Write the judged one-sentence entry to entry.txt in the output directory.

The sentence is the small lie told in the morning kitchen: the clean
laundry will be put away tonight, said while taking today's shirt off
the chair the other four have lived on since Tuesday.

Before writing, the text is checked against the brief it answers: the
1-240 character gate, and a single sentence — one final full stop and
no other sentence-ending punctuation, so nothing can be read as a
second sentence. A failed check raises instead of emitting an entry
that would not pass the gate. The file is written to a temporary name
and renamed into place, so the judged file is never seen half-written.
"""

import os

SENTENCE = (
    "I'll put the clean laundry away tonight, I tell myself while the "
    "kettle boils, taking today's shirt off the back of the chair where "
    "the other four have lived since Tuesday."
)

SENTENCE_ENDERS = ".!?"


def check_sentence(text):
    """Raise ValueError unless the text satisfies the brief's gate."""
    if not 1 <= len(text) <= 240 or not text.strip():
        raise ValueError("sentence outside the 1-240 character gate")
    if text != text.strip() or "\n" in text:
        raise ValueError("sentence must be one line with no padding")
    enders = [ch for ch in text if ch in SENTENCE_ENDERS]
    if enders != ["."] or not text.endswith("."):
        raise ValueError("sentence must be a single sentence, one final stop")


def main():
    check_sentence(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
