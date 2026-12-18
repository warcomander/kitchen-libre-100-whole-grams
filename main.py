"""Kitchen Libre 100: whole grams only, lavender leads.

Writes one short DIY perfume recipe (at most 800 characters) to
/output/entry.txt. An original inspired-by Libre blend for one 100g
bottle where every fragrance oil is a whole gram a beginner can weigh
on any kitchen scale: mandarin-blackcurrant-petitgrain top,
lavender-led heart with orange blossom and jasmine, and a
musk-vanilla-cedar-ambergris base, 20g oils + 80g perfumer's alcohol
(20% fragrance), tare-between-layers mixing so each layer checks
itself, 14-day maceration, and one patch-test safety note.
"""

import os

RECIPE = (
    "KITCHEN LIBRE 100 — whole grams only, lavender leads\n"
    "Original inspired-by recipe, not the proprietary formula. One 100g "
    "bottle, kitchen scale; buy oils in these names.\n"
    "TOP 5g: mandarin 3g, blackcurrant 1g, petitgrain 1g\n"
    "HEART 9g: lavender 5g, orange blossom 3g, jasmine 1g\n"
    "BASE 6g: musk 2g, vanilla 2g, cedar 1g, ambergris 1g\n"
    "Perfumer's alcohol 80g. Oils 20g + alcohol 80g = 100g (20% fragrance).\n"
    "1) Tare bottle. Top oils (5g), tare; heart (9g), tare; base (6g). "
    "Each layer checks itself; no decimals, no maths.\n"
    "2) Add alcohol to 100g total. Cap, shake 30 seconds, label date.\n"
    "3) Macerate 14 days dark, shake daily. Mandarin sparkles, lavender "
    "leads over orange blossom, vanilla-musk drydown. Harsh? Rest 7 days.\n"
    "Patch test: 1 spray inside elbow, wait 24h; do not wear if it "
    "itches or reddens."
)

NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
]


LAYER_GRAMS = {"top": 3 + 1 + 1, "heart": 5 + 3 + 1, "base": 2 + 2 + 1 + 1}


def check_recipe(text):
    assert LAYER_GRAMS == {"top": 5, "heart": 9, "base": 6}
    assert sum(LAYER_GRAMS.values()) + 80 == 100
    assert 1 <= len(text) <= 800, len(text)
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, note
    for marker in ["100g", "80g", "macerate 14 days", "patch test"]:
        assert marker in lowered, marker
    return text


def main():
    check_recipe(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
