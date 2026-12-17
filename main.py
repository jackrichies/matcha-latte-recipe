"""The Perfect Iced Matcha Latte in Grams: write the recipe to /output/entry.txt."""

import os

ENTRY = """Iced matcha latte: 4g ceremonial matcha, 60g water, 150g cold milk, 10g sugar syrup, 100g ice.
1. Sift matcha; whisk with 20g water at 75°C to a smooth paste.
2. Add 40g water; whisk in a fast W motion 20 seconds to glossy foam, no clumps.
3. Stir syrup into milk, pour over ice.
4. Pour matcha slowly over the back of a spoon onto milk for a clean green layer; stir to drink.
Tip: water above 80°C scorches matcha irreversibly bitter—75°C keeps it sweet and vivid.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, "entry must fit the 1-500 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"[{len(ENTRY)} chars, {len(ENTRY.split())} words -> /output/entry.txt]")


if __name__ == "__main__":
    main()
