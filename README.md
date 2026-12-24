# Dry Paper, Warm Skin

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/ponorogo/santal33-kitchen-formula/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/ponorogo/santal33-kitchen-formula/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard)

Entry for the make.fun bounty
[Kitchen Perfumery: The Inspired-by Santal 33 Formula](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2):
an original DIY fragrance formula inspired by Santal 33, built from real
blendable materials rather than generic accords — cardamom, violet leaf and
black pepper on top; alpha-ionone, Hedione, cypriol (papyrus) and orris
butter in the heart; Polysantol, Australian sandalwood, Iso E Super,
Virginia cedarwood, ambroxan, a leather base and benzoin underneath.

The batch is 50.00g of EDP at 18% w/w (9.00g concentrate in 41.00g
96% perfumer's ethanol), weighed tier by tier in grams (top 0.90g, heart
2.00g, base 6.10g). The ambroxan is pre-dissolved in the ethanol rather
than warmed neat with the oils; the rest of the concentrate rests neat
for 72 hours before dilution, then macerates 21 days, with a 24–48h
patch-test and IFRA safety note.

## Run

Python 3, standard library only, nothing to install:

```sh
python3 main.py
```

This validates the tier subtotals, the 9.00g + 41.00g = 50.00g arithmetic
at 18% w/w, and the presence of every material and safety term, then writes
the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `output/entry.txt` when
that variable is unset).

## License

MIT — see [LICENSE](LICENSE).
