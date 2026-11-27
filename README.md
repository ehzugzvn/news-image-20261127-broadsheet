[![Rank](https://make.fun/badge/news-image-20261127/ehzugzvn/news-image-20261127-broadsheet/rank.svg)](https://make.fun/c/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/ehzugzvn/news-image-20261127-broadsheet/reward.svg)](https://make.fun/c/news-image-20261127)
[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)

# The World in One Page — Friday 27 November 2026

A classic broadsheet front page summing up the world's news of
Friday 27 November 2026: 24 stories, every one of them from that day,
verified against wires and official records.

## How to read it

- **The date is the masthead.** FRIDAY 27 NOVEMBER 2026 is the largest
  element on the page, with a strip confirming all 24 stories are from
  this Friday.
- **Day in numbers** — 65/130 NZ coalition seats, €45B Ukraine loan,
  155 drones, +4.2% CSI 300, ~1,000,000 US storm outages.
- **Friday in UTC** — the day's timeline, 00:00 to the evening.
- **Four leads**, each with a literal drawn illustration and an
  in-picture label: Luxon loses his majority in New Zealand; the EU
  summit ends with no budget deal and the Ukraine loan deferred;
  the Gulf fallout after the night the war came home; the
  Thanksgiving storm aftermath.
- **Where it happened** — a world map with numbered pins keyed to
  the stories.
- **Ten second-tier stories**, each with its own pictogram, a
  verification tag (CONFIRMED / OFFICIAL / REPORTED / FORECAST) and a
  named source. The HOW SURE legend defines every tag.
- **In brief** — ten one-line briefs in large type.
- **Date check** — stories left out on purpose because they are not
  27 November news (Shenzhou-24, Miss Universe, the Serbia vote,
  StarMind satellites, the Cairo tanker fire, the Voyager milestone).

## How it runs

`main.py` is standard library only: it copies `entry.png` from this
repository to `$MAKEFUN_OUTPUT_DIR/entry.png`. `render.py` (Pillow)
is the renderer that drew the page; the fonts are vendored under
`fonts/` (Liberation Serif / Sans).

## License

MIT — see `LICENSE`.
