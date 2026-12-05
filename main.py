"""Write a quick student breakfast recipe to /output/entry.txt.

Use only the Python standard library and produce identical UTF-8 bytes on every run.
"""

import os

RECIPE = """The Golden Fridge-Raid Oatcake

One serving, one pan, one hob: a high-protein breakfast before class.

Ingredients: 2 eggs; 40 g rolled oats (4 tbsp); 30 g grated cheddar (a small handful); 60 g frozen peas (a small handful); 100 g Greek yogurt (5 tbsp); 1 slice bread; 1 tsp oil or butter; salt, pepper, chilli flakes.

1. Whisk eggs, oats, cheddar, peas, salt and pepper in a bowl. Rest 1 min.
2. Heat oil or butter in a wide pan over medium heat. Spread the mix into a thin round. Fry 2 min.
3. Flip; fry 2 min more until golden with crisp edges, melty cheese and a set centre. Meanwhile, toast bread beside it in the same pan, turning once, and season yogurt with salt and pepper.
4. Put oatcake on toast; add a cool yogurt dollop and chilli flakes. Eat straight away.

Time: about 9 minutes. Protein: roughly 38 g per serving; estimates total ~39 g (eggs 12 g + yogurt 10 g + cheddar 8 g + oats 5 g + bread 4 g)."""

OUTPUT_PATH = '/output/entry.txt'


def main() -> None:
    text = RECIPE.strip() + '\n'
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as output:
        output.write(text)
    print(f'wrote {OUTPUT_PATH}: {len(text)} characters')


if __name__ == '__main__':
    main()
