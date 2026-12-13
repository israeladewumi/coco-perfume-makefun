"""Write the pinned Coco Mademoiselle inspired-by perfume recipe.

The program is deterministic: it validates the exact recipe text and
writes it to /output/entry.txt for the make.fun gate (1-800 chars).
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 800

# Drop counts per layer; the recipe text states the same arithmetic.
TOP_DROPS = 4 + 4 + 2
HEART_DROPS = 5 + 4 + 3
BASE_DROPS = 2 + 1 + 3 + 2

RECIPE_LINES = [
    "Citrus Over Silk: inspired-by 10 ml spray, ready tomorrow",
    "You need: 10 ml spray bottle with dropper, perfumer's alcohol or "
    "high-proof vodka, and a craft-shop fragrance/essential-oil set.",
    "Add drops in order:",
    "1) Top: 4 Sicilian (sweet) orange, 4 bergamot (FCF, sun-safe). "
    "Keep 2 orange drops aside.",
    "2) Heart: 5 May rose, 4 jasmine, 3 lychee.",
    "3) Base: 2 patchouli, 1 vetiver, 3 vanilla, 2 white musk.",
    "Total: 10 top + 12 heart + 8 base = 30 drops. Fill to 10 ml with "
    "alcohol, cap, roll between palms 1 minute. Rest 24 hours in a dark "
    "cupboard, then add the 2 reserved orange drops and shake. This late "
    "citrus cap restores the bright opening.",
    "Patch-test on your inner elbow. Spray wrists/neck: orange-bergamot "
    "sparkle, rose-jasmine-lychee bloom, soft patchouli-vetiver-vanilla-"
    "musk trail.",
]

REQUIRED_PHRASES = [
    "Sicilian (sweet) orange",
    "bergamot",
    "May rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
]


def build_recipe():
    """Join the pinned lines into the exact entry text."""
    return "\n".join(RECIPE_LINES)


def validate(text):
    """Check length, plain ASCII, note order and drop arithmetic."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, limit {MAX_CHARS}")
    text.encode("ascii")  # raises if any non-ASCII character sneaks in
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase, position + 1)
        if found == -1:
            raise ValueError(f"missing or out-of-order phrase: {phrase}")
        position = found
    if (TOP_DROPS, HEART_DROPS, BASE_DROPS) != (10, 12, 8):
        raise ValueError("layer drop counts drifted from the recipe text")
    if TOP_DROPS + HEART_DROPS + BASE_DROPS != 30:
        raise ValueError("drop total must be exactly 30")
    if "10 top + 12 heart + 8 base = 30 drops" not in text:
        raise ValueError("recipe must state its own drop arithmetic")
    if text != text.strip():
        raise ValueError("recipe must not carry leading/trailing whitespace")


def main():
    text = build_recipe()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        read_back = handle.read()
    if read_back != text:
        raise ValueError("read-back does not match the pinned recipe")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
