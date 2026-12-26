import os
from pathlib import Path

recipe = (
    "Sandwich ½ cup grated sharp cheddar between 2 slices of sourdough, "
    "butter the outsides, pan-fry on low 4 min per side, then melt 1 tbsp "
    "cheddar under it for 1 min for a crisp lace skirt."
)
assert len(recipe) <= 200
pantry = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
(pantry / "entry.txt").write_text(recipe, encoding="utf-8")
