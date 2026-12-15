#!/usr/bin/env python3
"""Kitchen perfumery: an original inspired-by recipe.

Built only from the public note pyramid of La Vie Est Belle
-- blackcurrant and pear over iris, jasmine and orange
blossom, on praline, vanilla, patchouli and tonka bean --
this is a small, weighable 10-gram batch a beginner can mix
with a kitchen scale, cosmetic fragrance accords and
perfumer's alcohol. It is not the proprietary formula.
"""

import os

# (layer, note, grams of cosmetic fragrance accord)
FORMULA = [
    ("base", "praline accord", 0.40),
    ("base", "vanilla accord", 0.30),
    ("base", "patchouli accord", 0.20),
    ("base", "tonka bean accord", 0.20),
    ("heart", "iris accord", 0.50),
    ("heart", "jasmine accord", 0.40),
    ("heart", "orange blossom accord", 0.30),
    ("top", "pear accord", 0.40),
    ("top", "blackcurrant accord", 0.30),
]
ALCOHOL_GRAMS = 7.00
BATCH_GRAMS = 10.00
MAX_CHARS = 2400


def compose() -> str:
    """Render the recipe card from the formula table."""
    lines = [
        "Sweet Life, Kitchen Batch - inspired by La Vie Est Belle",
        "Makes one 10.00 g spray. You need a 0.01 g scale, a clean",
        "glass spray bottle, and cosmetic fragrance accords (not",
        "neat absolutes); follow each supplier's usage limits.",
        "",
        "Weigh into the bottle, base first, then heart, then top:",
    ]
    for layer, note, grams in FORMULA:
        lines.append(f"- {note} ({layer}): {grams:.2f} g")
    lines += [
        f"- perfumer's alcohol: {ALCOHOL_GRAMS:.2f} g",
        "",
        "Mixing: add the alcohol last, cap, and shake 30 seconds.",
        "Maceration: rest 14 days somewhere cool and dark, shaking",
        "once a day for the first week; the praline-vanilla base",
        "rounds out and the pear top softens. Spray on fabric",
        "first to judge it, since skin warms the patchouli.",
        "",
        "Patch test: dab a drop inside your elbow, wait 24 hours,",
        "and skip skin use if any redness or itching appears.",
    ]
    return "\n".join(lines)


def validate(text: str) -> str:
    """Check the amounts add up and the card stays short."""
    total = sum(grams for _, _, grams in FORMULA) + ALCOHOL_GRAMS
    if abs(total - BATCH_GRAMS) > 0.001:
        raise ValueError(f"formula totals {total:.2f} g, not 10.00 g")
    if not text.strip() or len(text) > MAX_CHARS:
        raise ValueError("recipe is blank or over the length budget")
    return text


def enforce_brief(text: str) -> str:
    """Guard what the brief judges, beyond mere arithmetic.

    Every public note must appear, the mixing and maceration
    steps must be present, the card must close on the patch
    test, and it must never claim to be the original formula.
    """
    lowered = text.lower()
    for note in ("blackcurrant", "pear", "iris", "jasmine",
                 "orange blossom", "praline", "vanilla",
                 "patchouli", "tonka"):
        if note not in lowered:
            raise ValueError(f"public note missing: {note}")
    for step in ("mixing:", "maceration:", "patch test:"):
        if step not in lowered:
            raise ValueError(f"required section missing: {step}")
    if "inspired by" not in lowered:
        raise ValueError("recipe must stay an inspired-by blend")
    if not text.rstrip().endswith("appears."):
        raise ValueError("recipe must close on the patch test")
    return text


def deliver(text: str) -> None:
    """Write the grader file when /output exists; always print."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    print(text)


def main() -> int:
    deliver(enforce_brief(validate(compose())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
