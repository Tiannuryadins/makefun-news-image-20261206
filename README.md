# THE WORLD TODAY — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Tiannuryadins/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Tiannuryadins/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for [news-image-20261206](https://make.fun/bounty/news-image-20261206):
"Sum up 6 December's world news in one image" ($100 pool, 50 places paid, 1st $20).

`main.py` (Python 3, standard library only) copies the sibling
`poster.png` — a 1024×1024 newspaper front page rendered at build time
by `render_poster.py` from verified 6 December 2026 news — to
`$MAKEFUN_OUTPUT_DIR/entry.png` (two runs produce identical bytes;
no network at runtime).

Structure (per the news-image playbook: every story illustrated, 35
stories in 3 layers, all dated and date-checked): 3 large leads —
Fort Hood gunman Nidal Hasan executed by firing squad (13 victims,
2009; pronounced dead 1:17 p.m. CT, 5 Dec); Nvidia falls 7.8% to
$138.81 after delaying its 10-Q and admitting control failures while
Bitcoin touches $41,679, its worst day since November 2022; China
tested a satellite-fired weapon against an Earth-launched missile in
late October, Adm. Paparo calling it "brazen" — plus 10 illustrated
cards (12 killed as Russia targets the Kaniv dam; 8 hostages killed in
the Pakistan mine attack; tunnel fire kills 26 in China; Gambia votes
as Barrow seeks a third term; Eisenkot set to form an Israeli
government; Saudi-led strikes answer Houthi threats; Gaza storm floods
20,000 tents; Trump names Mike Waltz press secretary; UK spy chief:
600,000 Russian troops killed; Trump in China for a trilateral summit
with Xi and Putin), a 7-stat number strip, 7 region tabs, a UTC
timeline, a world dot-map with today's flashpoints, and an index of 22
more stories. Every illustration is drawn fresh for this edition;
nothing is recycled from an earlier one.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
