# The Perfect Iced Matcha Latte in Grams

![make.fun](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)
![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/shubings/makefun-matcha-latte-20261217/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/shubings/makefun-matcha-latte-20261217/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A deterministic program that writes a short iced matcha latte recipe with every quantity in grams: whisking the concentrate at 75C, layering it over cold milk and ice, plus the 1:15 and 1:3 ratios that keep it bold instead of watery. The entry text is under 500 characters and identical on every run.

## Run

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set, otherwise `/output/entry.txt`, falling back to `./entry.txt`. Standard library only, no network.
