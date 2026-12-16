"""The 2 AM Three-Ingredient Snack Recipe Contest

### B — Kimchi Cheese Rice Pancake
Ingredients: 1 cup leftover cooked rice, 1/2 cup chopped kimchi, 1/2 cup shredded mozzarella.
Mix everything in a bowl. Press flat into a hot nonstick pan. Cook 4 minutes until the bottom crisps, flip once, cook 2 more. Eat straight from the pan: crunchy edges, molten middle, kimchi heat.
"""

import os

ENTRY = """### B — Kimchi Cheese Rice Pancake
Ingredients: 1 cup leftover cooked rice, 1/2 cup chopped kimchi, 1/2 cup shredded mozzarella.
Mix everything in a bowl. Press flat into a hot nonstick pan. Cook 4 minutes until the bottom crisps, flip once, cook 2 more. Eat straight from the pan: crunchy edges, molten middle, kimchi heat."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
