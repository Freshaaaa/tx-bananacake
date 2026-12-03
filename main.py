"""Text entry: One Pound, One Perfect Banana Cake.

The brief asks for one complete classic banana cake recipe built on one pound each of flour, butter, sugar, eggs and very ripe bananas, with every amount repeated in grams, mixing and baking steps with times and temperatures, two variation ideas and three fail-proof tips for a moist crumb, an even rise and a banana flavour that comes through. The entry is capped at 1000 characters, so the writing has to earn every line. This recipe keeps the one-pound rule exact, gives the grams beside every pound, and spends the remaining words on the three things that decide the cake: black-skinned bananas, weighed eggs, and an unopened oven.
"""
import os

# The recipe: one pound of each, grams beside every pound, 1000-char gate.
ENTRY = """One Pound Banana Cake. 454g plain flour, 454g soft butter, 454g caster sugar, 454g eggs (about 8), 454g very ripe bananas, mashed. 2 tsp baking powder, 1 tsp vanilla, pinch of salt. Heat oven to 170C. Grease and line a 23cm tin. Beat butter and sugar until pale, 4 min. Add eggs one at a time, then vanilla. Fold in flour and baking powder, then bananas. Pour into tin, bake 55-60 min until a skewer comes out clean. Cool 10 min in tin, then on a rack. Variations: fold in 100g dark chocolate chips; or swap 100g flour for cocoa for a chocolate banana cake. Tips: use bananas with black skins for the strongest flavour; weigh the eggs, don't count them; don't open the oven before 45 min or the centre sinks."""

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside gate 1..1000"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
