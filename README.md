# Citrus Over Silk - Coco Mademoiselle inspired-by perfume recipe

[![Bounty](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/israeladewumi/coco-perfume-makefun/rank.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/israeladewumi/coco-perfume-makefun/reward.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Entry for The Coco Mademoiselle Copycat Perfume Recipe Contest on make.fun.
`main.py` deterministically writes the pinned recipe below to
`/output/entry.txt` (783 chars, inside the 1-800 character gate), after
validating length, plain ASCII, the required note phrases in brief order and
the drop arithmetic, and read-back checking the file.

## The recipe

```
Citrus Over Silk: inspired-by 10 ml spray, ready tomorrow
You need: 10 ml spray bottle with dropper, perfumer's alcohol or high-proof vodka, and a craft-shop fragrance/essential-oil set.
Add drops in order:
1) Top: 4 Sicilian (sweet) orange, 4 bergamot (FCF, sun-safe). Keep 2 orange drops aside.
2) Heart: 5 May rose, 4 jasmine, 3 lychee.
3) Base: 2 patchouli, 1 vetiver, 3 vanilla, 2 white musk.
Total: 10 top + 12 heart + 8 base = 30 drops. Fill to 10 ml with alcohol, cap, roll between palms 1 minute. Rest 24 hours in a dark cupboard, then add the 2 reserved orange drops and shake. This late citrus cap restores the bright opening.
Patch-test on your inner elbow. Spray wrists/neck: orange-bergamot sparkle, rose-jasmine-lychee bloom, soft patchouli-vetiver-vanilla-musk trail.
```

## Why it works

- Every public note is visibly mapped to its layer: Sicilian orange and
  bergamot on top; May rose, jasmine and lychee in the heart; patchouli,
  vetiver, vanilla and white musk at the base.
- The arithmetic sums exactly and is stated in the text: 10 top + 12 heart +
  8 base = 30 drops in a 10 ml bottle. No scale, no percentages, no weeks of
  maceration - one bottle, one dropper, alcohol, and a craft-shop oil set.
- Its own idea is the late citrus cap: 2 orange drops are held back and added
  after a 24-hour rest, restoring the bright opening that DIY citrus blends
  usually lose first.
- Safety is built in: FCF (sun-safe) bergamot and a patch test before wear.

## Weakest leg

Nine separate oils is still a shopping list, and May rose, lychee and white
musk are craft-shop fragrance oils rather than supermarket items. Drop size
also varies by dropper, so strength varies a little between makers.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Licence

MIT - see [LICENSE](LICENSE).
