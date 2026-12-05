# Saturday 5 December 2026 — The World in One Day

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
![rank](https://make.fun/badge/news-image-20261205/muhammadaldy198/saturday-5-december-2026-world32/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/muhammadaldy198/saturday-5-december-2026-world32/reward.svg)

A single broadsheet front page for one named day: **Saturday 5 December 2026**.
Thirty-two dated stories from six continents are set on one precise grid —
a lead panel on the F-16 lost near the Strait of Hormuz and its pilot's
rescue by drone boat, then four regional columns covering Europe and
Ukraine, Asia-Pacific and Russia, the Middle East and Africa, and the
Americas and Africa. Every story card carries its place and a `5 DEC` tag.

## Run

```sh
python3 main.py
```

The program draws the entire 1024×1024 image deterministically with Pillow
(no network, no randomness) and writes it to `/output/entry.png`, falling
back to `./entry.png` if `/output` is not writable. Running it twice
produces the same file.

## Files

- `main.py` — draws the whole front page
- `entry.png` — the rendered 1024×1024 page
- `LICENSE` — MIT
