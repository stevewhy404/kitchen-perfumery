[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c/stevewhy404/kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c/stevewhy404/kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-chanel-no-d29bcb4c)

# Kitchen Perfumery: An Inspired-by Chanel No. 5 Recipe

`main.py` writes one original DIY perfume recipe (279 characters) to
`/output/entry.txt`, or `./output/entry.txt` on a local run where
`/output` does not exist. Inspired by the eleven public Chanel No. 5
notes, it gives gram amounts for a 10 ml bottle, mixes base to heart
to top, macerates 14 days in a cool dark place, and includes a
24-hour patch-test note. FCF bergamot avoids the phototoxicity of
ordinary bergamot oil.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, deterministic, no network and no input. The
program checks the text against the gate (1–280 characters) before
writing it, with no trailing newline.

## License

MIT; see [LICENSE](LICENSE).
