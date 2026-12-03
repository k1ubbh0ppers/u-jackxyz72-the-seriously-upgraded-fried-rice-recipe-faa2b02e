"""Smoky lap cheong golden-sand fried rice — writes the recipe to /output/entry.txt."""

# Entry gate: one recipe text, 1-1000 chars, written to /output/entry.txt.
import os

RECIPE = """SMOKY LAP CHEONG GOLDEN-SAND FRIED RICE
Rice: 3 cups cold day-old jasmine rice, grains broken apart.
Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp Shaoxing wine, 1/2 tsp sugar, white pepper.
Protein: 2 lap cheong links, diced; 2 salted yolks, steamed, mashed to sand.
Veg: 1/2 cup peas, 3 spring onions, sliced.
Egg: 2 eggs, beaten with a pinch of salt.
Aromatics: 3 garlic cloves, 1 tbsp ginger, minced; 2 tbsp oil.
1. Heat wok till it smokes, 1 min; swirl in oil.
2. Fry lap cheong 90 sec till edges crisp and fat renders.
3. Add garlic and ginger; stir 20 sec till fragrant.
4. Pour in egg; scramble 30 sec into ribbons.
5. Add rice and sauce; toss on high 3 min till dry and coated.
6. Fold in peas, onions and yolk sand; toss 1 min. Serve hot.
Variations: smoked bacon + paprika for lap cheong; smoked tofu + mushrooms, meat-free.
Tips: use cold day-old rice only; keep the wok ripping hot so rice fries, never steams; rest 20 sec between tosses for wok hei."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"Wrote {len(RECIPE) + 1} characters to {path}")


if __name__ == "__main__":
    main()
