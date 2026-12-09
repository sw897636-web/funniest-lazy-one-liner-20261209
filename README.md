# The Funniest Lazy One-Liner

[![make.fun](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/sw897636-web/funniest-lazy-one-liner-20261209/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/sw897636-web/funniest-lazy-one-liner-20261209/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

An entry for the [The Funniest Lazy One-Liner](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7) bounty on [make.fun](https://make.fun).

## The entry

`main.py` (Python 3, standard library only) writes one line — the funniest one-liner about being lazy — to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> I spent six hours automating a five-minute chore so I'd never have to do it again, and now I spend the five minutes it saves me every day just sitting here watching it work.

173 characters, one line, inside the 1–200 character gate. The line is a fixed string in the program, so the output is fully deterministic: run it twice into two different output directories and the two `entry.txt` files are byte-identical.

## Why this line

It follows the winning shape for this brief: the "efficient laziness" paradox, told flat and deadpan. Six hours of work to save five minutes a day is already a confession; the twist lands in the last few words — the saved time isn't spent on anything useful, it's spent sitting and watching the script work. Concrete numbers (six hours, five minutes) make the laziness believable instead of abstract, and the voice is a likably lazy one, not a try-hard quip.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
