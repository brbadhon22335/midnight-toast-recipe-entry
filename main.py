"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).

Recipe: Midnight Hot-Honey Peanut Butter Toast.
One slice of bread, four ordinary pantry ingredients:
salted butter, crunchy peanut butter, honey, chilli flakes.
"""

import os

RECIPE = (
    "Midnight Hot-Honey Peanut Butter Toast\n"
    "\n"
    "One thick slice of white bread. Four pantry staples: "
    "salted butter, crunchy peanut butter, honey, chilli flakes.\n"
    "\n"
    "Toast the bread until deep gold and crisp at the edges. "
    "Butter it while it is hot so the butter melts straight into "
    "the crumb. Spread the peanut butter on thick. Drizzle honey "
    "over the top, then scatter a pinch of chilli flakes. Eat it "
    "at once, while the butter is still warm, the honey is "
    "running, and the heat hits a second after the sweet."
)

# The brief allows one slice of bread and at most four pantry
# ingredients; enforce both in code so the entry cannot drift.
INGREDIENTS = ["salted butter", "crunchy peanut butter", "honey", "chilli flakes"]
assert len(INGREDIENTS) <= 4
for _ingredient in INGREDIENTS:
    assert _ingredient in RECIPE, _ingredient


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    # Gate guard: 1 to 600 characters, not only whitespace.
    assert 1 <= len(text.strip()) <= 600, len(text)
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
