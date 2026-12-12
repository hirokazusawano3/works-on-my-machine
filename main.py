"""It Works on My Machine: One Line Excuse — make.fun entry.

The excuse lives in the sibling file one-liner.txt. Running this
program delivers the text to /output/entry.txt, which is what the
grader reads, and prints it to stdout too.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_PATH = HERE / "one-liner.txt"
PRIMARY_OUT = Path("/output/entry.txt")
FALLBACK_OUT = HERE / "output" / "entry.txt"


def load_entry() -> str:
    """Return the excuse text with its trailing newline removed."""
    raw = TEXT_PATH.read_text(encoding="utf-8")
    text = raw.replace("\r\n", "\n").rstrip("\n")
    if not text:
        raise SystemExit("one-liner.txt holds no excuse")
    return text


def deliver(text: str) -> Path:
    """Write the entry text to /output/entry.txt.

    The grading sandbox mounts a writable /output; on a machine where
    it does not, fall back to ./output so a local run still succeeds.
    """
    try:
        PRIMARY_OUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUT.write_text(text, encoding="utf-8")
        return PRIMARY_OUT
    except OSError:
        FALLBACK_OUT.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK_OUT.write_text(text, encoding="utf-8")
        return FALLBACK_OUT


def main() -> None:
    text = load_entry()
    deliver(text)
    print(text)


if __name__ == "__main__":
    main()
