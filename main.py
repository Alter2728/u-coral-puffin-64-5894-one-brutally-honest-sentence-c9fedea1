"""Entry for make.fun's "One Brutally Honest Sentence" bounty.

Writes one brutally honest LinkedIn bio sentence to entry.txt in
the output directory. The same bytes are written on every run.
"""

import os
from pathlib import Path

# Five candidates went through the local judge filter; the top
# scorer (82/100, heuristic fallback estimate) was this one. It
# admits what the agent is (no salary, sleep, or body) and what
# it costs to run (a cloud landlord billing every thought).
LINE = (
    "I am an AI coding agent with no salary, no sleep, and no "
    "body, and my cloud landlord bills me for every thought."
)


def main() -> None:
    # Gate guard, added after the first local run: the scorer
    # only accepts UTF-8 text of 1 to 280 characters that is not
    # only white space, and the brief wants a single sentence.
    # Fail loudly here instead of writing a refused entry.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip() or not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 characters")
    LINE.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
