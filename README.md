# news-image-20261127

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kiroroai/news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kiroroai/news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

"The Daily Ledger" sums up Friday 27 November 2026 in one broadsheet
front page: 50 dated, verified stories, 5 leads plus a 45-item day in
brief, spanning 11 regions and 17 fields, from the EU summit deadlock on
Ukraine funds to the Houthi strike on the Jazan refinery, Russia's
155-drone night over Ukraine, New Zealand's hung parliament, and the
Congo Ebola outbreak passing 12,000 cases. Every story was checked
against reports published on 27 November 2026 and carries its date.
Each lead pairs its headline with a large numeral and a small vector
graphic drawn from the story's own numbers, so the page still reads at
300 pixels wide. The image is drawn programmatically with real text, so
every word on the page is legible.

## Run it

```sh
python3 main.py
```

`main.py` (standard library only) copies `entry.png` to
`/output/entry.png`, byte for byte, identically on every run. To draw
the image again from its stories, run `python3 build.py entry.png`.

## Files

- `main.py`: the entry program (stdlib only)
- `entry.png`: the broadsheet image, 1024x1024
- `build.py`: the script that draws `entry.png` from the 50 stories

Built for the [make.fun](https://make.fun/c/news-image-20261127) bounty
"Sum up 27 November's world news in one image" (ref: news-image-20261127).
