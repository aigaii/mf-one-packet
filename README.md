# One Packet, One Genius Upgrade

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/aigaii/mf-one-packet/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/aigaii/mf-one-packet/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

A one-sentence entry for the make.fun bounty "One Packet, One Genius
Upgrade": the single best real-world upgrade that turns a packet of
instant noodles into a restaurant-grade bowl, in at most 180 characters.

## The line

> Drizzle on black garlic oil—sliced garlic fried slowly in oil until deep mahogany—for smoky sweetness and a bitter edge that make thin broth taste slick and long-simmered.

Black garlic oil is the aromatic finishing oil ramen shops actually use:
one slow fry of sliced garlic in neutral oil, judged by colour, and a
drizzle over the finished bowl. It costs pennies, needs no special
equipment, and its smoky sweetness and bitter edge give a thin packet
broth the slick, dark depth of something long-simmered.

## How it works

`main.py` holds the sentence in a `LINE` constant, asserts it is a single
line of 1–180 characters with no surrounding whitespace, writes it to
`/output/entry.txt`, then reads the file back and asserts an exact match.
The module docstring records the eight candidate upgrades drafted, how
they compared against the judging criteria, and how the winning line was
revised.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
