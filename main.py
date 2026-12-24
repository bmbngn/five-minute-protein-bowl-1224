#!/usr/bin/env python3
"""Five-minute high-protein bowl entry.

Design: a whipped Greek-yogurt base (lemon, garlic, salt) instead of a
plain ingredient list, topped with tuna for the protein bulk, cucumber and
tomato for freshness, chili crisp for heat, and crushed crackers for the
crunch contrast. The numbers are honest and checkable: 200 g Greek yogurt
contributes roughly 20 g protein and 100 g tuna roughly 26 g, so the
~46 g claim holds; everything is no-cook assembly, so 4 minutes is real.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Whip 200g Greek yogurt with lemon, garlic, salt; top with 100g tuna, "
    "cucumber, tomato, chili crisp, crushed crackers. "
    "Creamy-crunchy, ~46g protein, 4 minutes."
)
MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the competition gate exactly before writing anything."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows {MAX_CHARS}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def audit(entry: str) -> None:
    """Self-check the recipe's measurable claims before it ships.

    Protein arithmetic, using conservative everyday values:
      200 g Greek yogurt  ~10 g protein per 100 g  -> ~20 g
      100 g canned tuna   ~26 g protein per 100 g  -> ~26 g
      cucumber, tomato, chili crisp, crackers      -> ~0-1 g, ignored
    Total ~46 g, which is exactly the claim printed in the entry; the
    audit recomputes it so the headline number can never drift away
    from the stated portions. Time claim: whipping yogurt and opening
    a tuna can is no-cook assembly, honestly inside 4 minutes, which
    beats the five-minute brief with margin. Texture claim: the entry
    must keep both halves of the contrast (creamy whipped base and
    crunchy crushed crackers) because that contrast, not the raw
    ingredient list, is the differentiator.
    """
    yogurt_protein = 200 * 10 // 100
    tuna_protein = 100 * 26 // 100
    total_protein = yogurt_protein + tuna_protein
    if f"~{total_protein}g protein" not in entry:
        raise ValueError("protein claim does not match stated portions")
    if "4 minutes" not in entry:
        raise ValueError("time claim missing from entry")
    if "Whip" not in entry or "crushed crackers" not in entry:
        raise ValueError("creamy-crunchy technique contrast missing")


def main() -> int:
    validate(ENTRY)
    audit(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
