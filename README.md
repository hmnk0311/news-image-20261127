# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/hmnk0311/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/hmnk0311/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

THE FRIDAY GLOBE is a single-page newspaper drawn for **Friday
27 November 2026**. This final edition was compiled on Saturday
morning in Tokyo, once Friday had ended in every time zone, and
carries **36 stories from 6 continents** on one 1024x1024 page,
laid out so the date and the main headlines stay readable even
when the page is shrunk to a thumbnail. It replaces an early
edition submitted on Friday morning.

The lead is the completed Brussels story: the EU summit ended
on Friday with no deal on the 2028-34 budget or the EUR 45bn
loan for Ukraine — but the day did settle the ECB succession,
with Spain's Pablo Hernandez de Cos winning the race to succeed
Christine Lagarde. A boxed second lead covers Friday's
escalation at Hormuz, where another tanker struck a mine and
the US said it had disabled a ship breaching its Iran blockade.
A black strip carries Black Friday: Wall Street's shortened
session capped its best week since 2025, and online sales
reached $9.7bn by early evening. Below sit a small world map
with numbered pins and 36 numbered briefs in three columns.
Where a story rests on one side's account, the page says so.

This repository is an entry in the make.fun bounty
[Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127).
The last submission before the deadline is the one that counts.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` relies only on the Python standard library. It walks
the bundled `entry.png` chunk by chunk, checking the PNG
signature, every chunk CRC, the 1024x1024 size cap and the
1 MiB file cap, then writes the image into the output directory
with a plain direct write — no temporary file ever appears in
the output folder — and verifies the result by SHA-256.
Two runs produce identical bytes.

## Files

- `main.py` — the entrypoint described above.
- `entry.png` — the front-page image itself.
- `SOURCES.md` — the source behind each story on the page.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).

---
<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
