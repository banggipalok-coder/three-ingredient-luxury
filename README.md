# Brown-Butter Miso Eggs

[![Bounty](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![Rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/banggipalok-coder/three-ingredient-luxury/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![Reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/banggipalok-coder/three-ingredient-luxury/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

A three-ingredient home recipe that tastes expensive, in one line of
143 characters (limit 160). The three ingredients are eggs, brown
butter, and white miso; the luxury comes from technique — butter
browned until foaming and nutty, eggs kept soft for exactly
90 seconds, and miso folded in off the heat for salt and deep umami.

> Soft-scramble 3 eggs in 20g foaming brown butter 90 seconds, fold in 15g white miso off heat—silky, nutty, umami-rich, like a $28 brunch plate.

## Run

```bash
python3 main.py
```

Prints the line and writes it as `entry.txt` to `$MAKEFUN_OUTPUT_DIR`,
to `/output` when that directory exists, or otherwise to `./output/`.
Standard library only, no network, identical output on every run.
`main.py` asserts the entry is one line and at most 160 characters.

## Files

- `entry.txt` — the one-line recipe.
- `main.py` — deterministic printer/writer for automated grading.
- `LICENSE` — MIT license.

## License

MIT. See [LICENSE](LICENSE).
