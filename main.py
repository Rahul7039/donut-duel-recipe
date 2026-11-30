"""Donut Duel entry: writes the Golden Cloud Donuts recipe to /output/entry.txt.

The recipe is a single complete donut recipe for 1 kg of high-protein flour,
kept under the 1000-character gate: exact amounts, timed kneading/proofing/
frying steps with temperatures, two topping variations and three fail-proof
tips (not greasy, full rise, stay soft).
"""

import os

RECIPE = """GOLDEN CLOUD DONUTS — 1 kg high-protein flour. Makes about 30.
DOUGH: 1 kg high-protein flour, 11 g instant yeast, 120 g sugar, 16 g salt, 4 eggs (200 g), 420 ml warm milk (38°C), 100 g soft butter, 2 tsp vanilla.
1. Whisk dry goods. Add eggs, milk, vanilla; mix to a shaggy dough. Rest 20 min so the strong flour hydrates.
2. Knead 10–12 min, then beat in butter bit by bit; knead 5 min more to a windowpane.
3. Rise 60–90 min at 26°C until doubled. Roll 1.5 cm thick, cut 8 cm rings.
4. Proof 30–40 min until puffy; a poke springs back slowly.
5. Fry in oil at 175°C, 90 sec a side, 3–4 at a time, until deep gold. Drain on a rack.
TOPPINGS: (1) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm. (2) Cinnamon sugar: toss warm donuts in 150 g sugar + 2 tsp cinnamon.
TIPS: (1) Hold oil at 175°C — cooler oil soaks in and turns donuts greasy. (2) Never over-proof: a collapsed donut won't rise in the fryer. (3) Glaze warm, store airtight — cloud-soft for 8 hours."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
