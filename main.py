#!/usr/bin/env python3
"""Write one short DIY perfume recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Original inspired-by blend built from Coco Mademoiselle's public notes.
Standard library only; no network, no secrets.
"""

import os
from pathlib import Path

# Drops per note, grouped the way the public notes are described.
LAYERS = [
    ("TOP", [("Sicilian orange", 9), ("bergamot FCF", 9)]),
    ("HEART", [("May rose", 11), ("jasmine", 7), ("lychee", 6)]),
    ("BASE", [("patchouli", 6), ("vetiver", 2), ("vanilla", 5),
              ("white musk", 5)]),
]

ALCOHOL_ML = 12
BOTTLE_ML = 15
DROPS_PER_ML = 20  # typical dropper; 60 drops is about 3 ml of oils
LYCHEE_IN_BASE = 3  # half the lychee cushions the base; half stays in heart


def check_recipe() -> int:
    names = [name for _, notes in LAYERS for name, _ in notes]
    assert names == [
        "Sicilian orange", "bergamot FCF",
        "May rose", "jasmine", "lychee",
        "patchouli", "vetiver", "vanilla", "white musk",
    ], "all nine public notes, each in its described layer"
    layer_totals = [sum(drops for _, drops in notes) for _, notes in LAYERS]
    assert layer_totals == [18, 24, 18], layer_totals
    total_drops = sum(layer_totals)
    assert total_drops == 60
    oil_ml = total_drops / DROPS_PER_ML
    assert oil_ml == 3.0
    assert oil_ml + ALCOHOL_ML == BOTTLE_ML
    lychee = dict(LAYERS[1][1])["lychee"]
    assert 0 < LYCHEE_IN_BASE < lychee
    assert lychee - LYCHEE_IN_BASE == 3
    return total_drops


def build_entry() -> str:
    total_drops = check_recipe()
    drops_line = "; ".join(
        label + " " + ", ".join(f"{name} {drops}" for name, drops in notes)
        for label, notes in LAYERS
    )
    lines = [
        "Lychee-Cushion Mademoiselle, inspired-by (not Chanel's): "
        "15ml spray, one afternoon. Need: 15ml spray bottle+funnel, "
        "dropper fragrance oils, 12ml perfumer's alcohol/190-proof vodka.",
        f"{total_drops} drops oils (~3ml): {drops_line}.",
        "1) Base in bottle + 3 lychee; swirl 30 sec. Twist: "
        "lychee-vanilla cushion carries fruit to drydown.",
        "2) Add rose, jasmine, last 3 lychee; swirl.",
        "3) Orange + bergamot last, citrus stays vivid; "
        "funnel in alcohol, cap, shake 20 sec.",
        "4) Rest dark 48h, shake twice daily: wear this weekend, "
        "rounder in a week. Sharp? +2 musk next time; flat? +2 bergamot.",
        "Patch-test elbow 24h; stop if itchy. Flammable: no flame, "
        "ventilate. Keep from eyes/children; store cool/dark.",
    ]
    entry = "\n".join(lines)
    assert 1 <= len(entry) <= 800, len(entry)
    assert entry == entry.strip() and "\n\n" not in entry
    return entry


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
