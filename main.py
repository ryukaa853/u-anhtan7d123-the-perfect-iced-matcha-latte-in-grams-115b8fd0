import os
from pathlib import Path

ENTRY = (
    "Iced Matcha Latte: Sift 4 g ceremonial matcha into a bowl, add 40 g "
    "water at 75°C, and whisk in a fast W motion for 20 seconds until glossy "
    "and foamy. Stir in 12 g honey. Fill a glass with 120 g ice and 170 g "
    "cold milk, then pour the matcha slowly over the back of a spoon so it "
    "layers on top. Tip: keep whisking water at or below 80°C — hotter makes "
    "it bitter; a 1:10 matcha-to-water ratio keeps it smooth yet strong.\n"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
