#!/usr/bin/env python3
"""Dry Paper, Warm Skin — inspired-by Santal 33 kitchen perfume formula."""

import os

TITLE = "Dry Paper, Warm Skin"

# Grams of fragrance concentrate, grouped by note tier.
TOP = [
    ("cardamom oil", 0.50),
    ("violet leaf abs. 10% in DPG", 0.30),
    ("black pepper", 0.10),
]
HEART = [
    ("alpha-ionone", 0.60),
    ("Hedione", 0.70),
    ("cypriol/papyrus oil", 0.40),
    ("orris butter", 0.30),
]
BASE = [
    ("Polysantol", 2.30),
    ("Australian sandalwood", 1.20),
    ("Iso E Super", 1.05),
    ("Virginia cedar", 0.60),
    ("ambroxan", 0.35),
    ("Suederal LT leather base", 0.35),
    ("benzoin resinoid", 0.25),
]
ETHANOL_G = 41.00

ENTRY = (
    "Dry Paper, Warm Skin — inspired-by Santal 33, 50.00g EDP, 18% w/w: "
    "9.00g concentrate + 41.00g 96% perfumer's ethanol.\n"
    "TOP 0.90g: cardamom oil 0.50g, violet leaf abs. 10% in DPG 0.30g, "
    "black pepper 0.10g.\n"
    "HEART 2.00g: alpha-ionone 0.60g, Hedione 0.70g, "
    "cypriol/papyrus oil 0.40g, orris butter 0.30g.\n"
    "BASE 6.10g: Polysantol 2.30g, Australian sandalwood 1.20g, "
    "Iso E Super 1.05g, Virginia cedar 0.60g, ambroxan 0.35g, "
    "Suederal LT leather base 0.35g, benzoin resinoid 0.25g.\n"
    "Weigh 0.01g scale, clean pipettes. Warm base+heart (no ambroxan) "
    "35C till orris/benzoin flow; cool, add top, rest neat 72h dark. "
    "Dissolve ambroxan in ethanol, combine in dark glass. "
    "Macerate 21 days cool/dark, shake alternate days; strip-test "
    "d7/14/21 (dry paper, leather, creamy woods); chill+filter if "
    "sediment.\n"
    "Safety: patch-test inner forearm 24-48h, stop if red/itchy; check "
    "supplier IFRA limits. Flammable: ventilate, no flames; avoid "
    "eyes/broken skin, never ingest, keep from children/pets, label "
    "date/ingredients."
)


def validate() -> None:
    tiers = {"TOP": TOP, "HEART": HEART, "BASE": BASE}
    subtotals = {
        name: round(sum(grams for _, grams in items), 2)
        for name, items in tiers.items()
    }
    assert subtotals == {"TOP": 0.90, "HEART": 2.00, "BASE": 6.10}, subtotals
    concentrate = round(sum(subtotals.values()), 2)
    total = round(concentrate + ETHANOL_G, 2)
    assert concentrate == 9.00, f"concentrate {concentrate:.2f}g != 9.00g"
    assert total == 50.00, f"batch {total:.2f}g != 50.00g"
    assert round(concentrate / total * 100, 2) == 18.00, "dilution != 18% w/w"

    for name, subtotal in subtotals.items():
        assert f"{name} {subtotal:.2f}g" in ENTRY, f"missing {name} subtotal"
    for items in tiers.values():
        for material, grams in items:
            assert f"{material} {grams:.2f}g" in ENTRY, f"missing {material}"
    for required in (
        "50.00g", "18% w/w", "9.00g concentrate", "41.00g",
        "96% perfumer's ethanol", "10% in DPG", "0.01g scale",
        "rest neat 72h", "Dissolve ambroxan in ethanol", "chill+filter",
        "Macerate 21 days", "patch-test", "24-48h", "IFRA",
        "Flammable", "sandalwood", "cardamom", "leather", "papyrus",
    ):
        assert required in ENTRY, f"missing required term: {required}"
    assert len(ENTRY) <= 1000, f"ENTRY is {len(ENTRY)} chars, limit is 1000"


def main() -> None:
    validate()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
