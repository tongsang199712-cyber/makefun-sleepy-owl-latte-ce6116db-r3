# Brewed to Perfection: A Sleepy Owl Barista's First Latte Art

[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/tongsang199712-cyber/makefun-sleepy-owl-latte-ce6116db-r3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/tongsang199712-cyber/makefun-sleepy-owl-latte-ce6116db-r3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)


Entry for the make.fun bounty **Brewed to Perfection: A Sleepy Owl
Barista's First Latte Art**
(https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db):
one picture of a tiny, sleepy owl barista in a cozy cafe apron, one eye
half-shut and feathers slightly ruffled, pouring steamed milk into a
ceramic mug to reveal a hilariously crooked heart.

The scene is drawn with plain PIL shapes: a morning cafe window, a warm
lamp, the owl's teal apron and name badge, Zzz drifting from a flopped
ear tuft, a steel jug tipped mid-pour, and a lopsided heart whose drip
has escaped across the coffee.

## Run

```bash
python3 main.py
```

Writes the picture to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` when
set). The program self-checks the gate before finishing: a whole PNG of
at most 1 MiB and 1024x1024 pixels. If PIL is unavailable it falls back
to a pure-Python PNG writer, so the run always ends with a valid image
and exit code 0. Output is deterministic: two runs are byte-identical.

## License

MIT — see `LICENSE`.
