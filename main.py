"""Fridge Raid Breakfast: writes the recipe to /output/entry.txt.

Stdlib only, deterministic: the same bytes on every run.
"""

import os

RECIPE = """The Golden Fridge-Raid Oatcake

Ingredients (1 serving): 2 eggs; 40 g rolled oats (4 tbsp); 30 g grated cheddar (a small handful); 60 g frozen peas (a small handful); 100 g Greek yogurt (5 tbsp); 1 slice bread; 1 tsp oil or butter; salt, pepper, chilli flakes.

1. Crack the eggs into a bowl and whisk in the oats, cheddar, peas, salt and pepper. Rest 1 minute so the oats soften.
2. Heat the oil in a small pan over medium-high heat. Pour in the mix, spread it flat and cook 2 minutes until the edges set.
3. Flip it (slide onto a plate, turn back into the pan) and cook 2 minutes more until golden and the cheese melts.
4. While it cooks, toast the bread and stir a pinch of salt into the yogurt.
5. Slide the oatcake onto the toast, dollop the yogurt on top and scatter chilli flakes. Eat hot.

Time: about 9 minutes. One pan, one hob. Protein: ~38 g per serving (eggs 12 g + yogurt 10 g + cheddar 8 g + oats 5 g + bread 4 g, roughly)."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} characters")


if __name__ == "__main__":
    main()
