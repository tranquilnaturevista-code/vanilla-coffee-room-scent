#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

Writes a deterministic English recipe to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt`` when OUTPUT_DIR is set, for local tests).
The recipe is a water-based simmer pot made from ordinary kitchen
ingredients: room scent only, never for skin, and with no flammable
solvents.
"""

import os
import sys
from pathlib import Path

ENTRY = """Luxury Vanilla Coffee Room Scent

Ingredients: 500 ml water; 3 tbsp (18 g) ground coffee; 1 vanilla pod, split, seeds scraped out; 1 tbsp (12 g) dark brown sugar; 1 cinnamon stick (5 cm); 1 tsp (2 g) cocoa powder.

Method: Put everything, pod included, in a small saucepan. Heat until just boiling, then lowest simmer, lid ajar. Simmer 20 minutes for the scent to bloom, then steam gently up to 2 hours, topping up 100 ml hot water every 30 minutes so it never boils dry.

Aroma: Deep roasted coffee softened by creamy vanilla, caramel warmth, a whisper of cinnamon, faint cocoa depth — a quiet luxury cafe lounge, rich, never sickly sweet.

Safety: Room scent only — not for skin, not to drink. Never leave unattended; keep from children and pets; ventilate afterwards."""

# Words that would imply a flammable solvent; the recipe must avoid them.
BANNED_WORDS = (
    "alcohol",
    "ethanol",
    "methanol",
    "isopropanol",
    "vodka",
    "spirit",
    "acetone",
    "kerosene",
    "petrol",
    "gasoline",
    "flammable solvent",
)


def validate(text: str) -> None:
    """Raise ValueError if the entry breaks any competition rule."""
    if not text.strip():
        raise ValueError("entry is blank")
    # Must be encodable as UTF-8.
    text.encode("utf-8")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    lowered = text.lower()
    if "room scent only" not in lowered:
        raise ValueError("entry must state it is room-only")
    if "not for skin" not in lowered:
        raise ValueError("entry must state it is not for skin")
    for word in BANNED_WORDS:
        if word in lowered:
            raise ValueError(f"entry mentions banned flammable solvent: {word}")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    # Read back and verify exactly what landed on disk.
    written = target.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("read-back does not match the entry text")

    print(f"Wrote {target} ({len(written)} characters, {len(written.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
