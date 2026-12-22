"""Entry for make.fun contest: Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes the exact confirmed entry text to /output/entry.txt and prints it.
The formula is also kept as structured data below, and a self-check verifies
the entry stays within the 1-1000 character limit and uses only the seven
allowed notes before anything is written.
"""

import os

# Structured formula (grams), mirroring the entry text exactly.
FORMULA_GRAMS = {
    "top": {"Almond": 0.9, "Coffee": 0.9},
    "heart": {"Tuberose": 1.5, "Jasmine sambac": 1.2},
    "base": {"Tonka bean": 1.8, "Cacao": 1.1, "Vanilla": 1.6},
    "solvent": {"Perfumer's alcohol": 41.0},
}

ALLOWED_NOTES = {
    "almond", "coffee", "tuberose", "jasmine sambac",
    "tonka bean", "cacao", "vanilla",
}

ENTRY = """DIY Good Girl-Inspired Eau de Parfum (50g, 18% concentrate)
Formula (skin-safe cosmetic accords):
Top: Almond 0.9g, Coffee 0.9g
Heart: Tuberose 1.5g, Jasmine sambac 1.2g
Base: Tonka bean 1.8g, Cacao 1.1g, Vanilla 1.6g
Solvent: Perfumer's alcohol 41.0g
Steps:
Sanitize a glass beaker and weigh all 7 notes on a 0.01g scale. Swirl 1 minute to form the concentrate.
Add 41.0g perfumer's alcohol, stir gently to avoid excess bubbles, and transfer to a dark spray bottle.
Maceration & curing: Rest in a cool, dark spot for 3 weeks, swirling gently once a week so the sharp top notes round into the base.
Safety: Perform a 24-hour inner-forearm patch test before wearing. Avoid eyes, broken skin, and open flames; stop if irritation occurs."""


def self_check(entry):
    """Verify contest constraints; raise ValueError if any fail."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry length {len(entry)} outside 1-1000 characters")
    notes = set()
    for stage in ("top", "heart", "base"):
        notes.update(name.lower() for name in FORMULA_GRAMS[stage])
    if notes != ALLOWED_NOTES:
        raise ValueError(f"notes {sorted(notes)} do not match the allowed set")
    total = sum(g for stage in FORMULA_GRAMS.values() for g in stage.values())
    if abs(total - 50.0) > 1e-9:
        raise ValueError(f"formula totals {total}g, expected 50.0g")
    for required in ("patch test", "Maceration", "0.01g scale"):
        if required not in entry:
            raise ValueError(f"entry is missing required detail: {required}")


def main():
    self_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
