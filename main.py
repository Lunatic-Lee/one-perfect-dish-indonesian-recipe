#!/usr/bin/env python3
"""Write the Nasi Goreng recipe entry to /output/entry.txt.

Entry for make.fun's "One Perfect Dish: The Indonesian Recipe Bounty":
a single Indonesian fried rice recipe, written to /output/entry.txt
and nothing else.
"""

import os

RECIPE = """Nasi Goreng - Indonesian fried rice, serves 2.
Ingredients: 3 cups day-old cooked jasmine rice, 2 eggs, 200g chicken thigh, diced, 3 shallots, 3 garlic cloves, 2 red chillies, 1 tsp shrimp paste (terasi), 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp fish sauce, 2 spring onions, sliced, 1 tomato, wedged, 2 tbsp oil, fried shallots (bawang goreng) and cucumber to serve.
1. Pound shallots, garlic, chillies and terasi into a paste.
2. Heat oil in a wok over high heat until shimmering. Fry the paste 1 minute until fragrant.
3. Add chicken; stir-fry 3-4 minutes until browned and cooked through.
4. Push aside, scramble the eggs 30 seconds, then mix in.
5. Add rice, kecap manis, soy sauce and fish sauce. Toss on high heat 3-4 minutes until every grain is glossy and smoky, with a few crisped edges.
6. Fold in spring onions and tomato; cook 30 seconds more.
Serve hot, topped with bawang goreng, cucumber and a fried egg. Sweet, smoky, salty - the wok breathes fire into yesterday's rice."""


def main():
    assert 1 <= len(RECIPE) <= 1000, "entry must be 1-1000 characters"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    # Only chmod the file this program wrote, never the /output directory.
    os.chmod(path, 0o644)
    # Read back and verify the written file matches the recipe exactly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == RECIPE, "entry.txt does not match the recipe"


if __name__ == "__main__":
    main()
