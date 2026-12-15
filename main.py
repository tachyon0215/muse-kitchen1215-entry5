"""Kitchen Perfumery entry generator for make.fun.

Writes the fixed submission text to ``entry.txt`` inside the directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable (default
``/output``).  Uses only the Python standard library and is fully
deterministic: the same text is written on every run.
"""

import os
from pathlib import Path

ENTRY_TEXT = """Kitchen La Vie Est Belle (makes 30 g)
Weigh into a clean 30 ml glass bottle, in grams:
Blackcurrant bud absolute 0.6
Pear fragrance oil 1.4
Iris butter 0.5
Jasmine absolute 0.8
Orange blossom absolute 1.0
Praline accord 1.6
Vanilla tincture 2.2
Patchouli oil 0.7
Tonka tincture 1.2
Perfumer's alcohol 20.0
Total: exactly 30.0 g.
Steps: 1. Add base notes first (praline, vanilla, patchouli, tonka). 2. Add heart (iris, jasmine, orange blossom), then top (blackcurrant, pear). 3. Pour in the alcohol, cap and shake for 10 seconds. 4. Macerate 14 days in a cool, dark cupboard, shaking gently every other day. 5. Rest 2 days and pour into a spray bottle.
Patch test: put one drop on your inner elbow, wait 24 hours, and do not use it if your skin reacts."""

MIN_CHARS = 1
MAX_CHARS = 800


def validate(text: str) -> None:
    """Raise ValueError if the entry text breaks the gate rules.

    The gate requires a UTF-8 text of 1 to 800 characters that is not
    only white space, so the text must be non-empty (after stripping
    surrounding whitespace) and no longer than ``MAX_CHARS`` characters.
    """
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < MIN_CHARS:
        raise ValueError(f"entry text is {len(text)} chars; minimum is {MIN_CHARS}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars; limit is {MAX_CHARS}")


def render_entry() -> str:
    """Return the exact file contents: the entry text plus one newline."""
    return ENTRY_TEXT + "\n"


def main() -> Path:
    """Validate the entry text, write ``entry.txt``, and return its path."""
    validate(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(render_entry(), encoding="utf-8")
    return entry_path


if __name__ == "__main__":
    main()
