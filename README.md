# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/ukyo9k/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/ukyo9k/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026: the
Gulf on edge after an Iranian drone strike in Kuwait killed two Italians,
Washington's proposed tariffs on 14 economies, Ukraine hitting Russian
refineries, Israeli strikes in Gaza, a fuel tanker blast near Cairo, a mine
flood in West Java, and the 100th Macy's Thanksgiving Day Parade postponed
for the first time in a century. Drawn from scratch with Python (PIL) from
stories verified against Reuters, AP, Al Jazeera and Euronews reporting of
that day.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, first checking the file's PNG magic bytes,
its committed sha256, and that it stays within the 1024×1024 pixel and
1 MiB limits, then verifying the copy byte-for-byte. Two runs produce
byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
