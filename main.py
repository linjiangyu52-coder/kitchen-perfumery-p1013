#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Builds one short recipe from a weighed ingredient table, checks the
batch maths (30 g total, 20% concentrate, coffee ahead of vanilla),
and writes it to /output/entry.txt within the 1000-character gate.
"""

import os

# (name as printed, grams) - aroma materials first, carrier last.
INGREDIENTS = [
    ("black coffee CO2", 2.10),
    ("vanilla absolute", 1.50),
    ("jasmine absolute", 0.50),
    ("orange blossom absolute", 0.40),
    ("pear accord", 0.25),
    ("pink pepper oil", 0.10),
    ("patchouli oil", 0.45),
    ("cedarwood oil", 0.70),
    ("perfumer's alcohol", 24.00),
]

TITLE = "Midnight Roast, Vanilla Underneath - 30g, 20% parfum"

STEPS = [
    "1) In an amber bottle add patchouli, cedar, vanilla and coffee; "
    "swirl to blend. Coffee stays ahead of vanilla: bitter and dark, "
    "not dessert.",
    "2) Add jasmine, orange blossom, pear and pink pepper - enough "
    "lift, never fruity. Add half the alcohol, shake 30 seconds, "
    "add the rest, shake again.",
    "3) Cap, label, macerate 14 days cool and dark, shaking daily "
    "week one; cure 7 more days undisturbed. Chill 2 hours, "
    "coffee-filter only if cloudy, bottle.",
    "Bench note: if vanilla wins after curing, stir in 0.10g coffee, "
    "rest 3 days; if it bites, add 0.10g vanilla.",
    "Safety: cosmetic-grade materials within supplier/IFRA limits; "
    "patch-test inside the elbow, wait 24 hours, stop if irritated. "
    "Flammable; avoid eyes and broken skin.",
]


def build_recipe():
    total = sum(grams for _, grams in INGREDIENTS)
    concentrate = total - INGREDIENTS[-1][1]
    by_name = dict(INGREDIENTS)
    assert abs(total - 30.00) < 1e-9, total
    assert abs(concentrate / total - 0.20) < 1e-9, concentrate
    # The brief in one inequality: bitter coffee carries, vanilla follows.
    assert by_name["black coffee CO2"] > by_name["vanilla absolute"]
    # Florals, fruit and spice stay in check; woods only ground it.
    lift = sum(by_name[n] for n in ("jasmine absolute",
                                    "orange blossom absolute",
                                    "pear accord", "pink pepper oil"))
    ground = by_name["patchouli oil"] + by_name["cedarwood oil"]
    assert lift < by_name["vanilla absolute"]
    assert ground < by_name["black coffee CO2"]

    weighed = "; ".join(f"{name} {grams:.2f}" for name, grams in INGREDIENTS)
    lines = [TITLE, f"Weigh, 0.01g scale (g): {weighed}."] + STEPS
    recipe = "\n".join(lines)
    assert 1 <= len(recipe) <= 1000, len(recipe)
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in recipe.lower(), note
    return recipe


def main():
    recipe = build_recipe()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(recipe)
    os.chmod(path, 0o644)
    print(f"wrote {len(recipe)} characters to {path}")
    print(recipe)


if __name__ == "__main__":
    main()
