#!/usr/bin/env python3
"""Placard from 3026 — one museum wall card for a 2026 rice cooker.
Writes the label verbatim to entry.txt.

The label treats the rice cooker as a serious artifact: a lidded
electric pot that boiled rice in twenty minutes and then, by design,
kept it warm for the rest of the day. The joke is the gap between
the solemn curatorial voice and the mundane truth — the "keep warm"
function its owners called essential was used, in practice, to
forget the rice entirely. One sentence, flat and official throughout,
never winking at the reader. The specifics are all real 2026 habits:
the twenty-minute cook cycle, the keep-warm light that stayed on
for hours, and the pot left on the counter until someone remembered it.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = (
    "This lidded electric pot, the 2026 rice cooker, boiled rice in twenty "
    "minutes and then kept it warm for the rest of the day, a function its "
    "owners called essential and used, in practice, to forget the rice entirely."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
