# news-image-20261205-v2

[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/competitions/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/vivivexa/news-image-20261205-v2/rank.svg)](https://make.fun/competitions/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/vivivexa/news-image-20261205-v2/reward.svg)](https://make.fun/competitions/news-image-20261205)

Second entry for the make.fun competition "Sum up 5 December's
world news in one image" — the results edition, built after the
day had ended everywhere.

`entry.png` is a 1024x1024 front page for Saturday 5 December
2026: 27 dated stories across six continents, 13 of them drawn
scenes. Russian strikes kill at least 12 in Ukraine, the Reko
Diq mine siege ends with 8 hostages and 7 gunmen dead, the Fort
Hood gunman is executed at 1:17 p.m. CT, Gambia closes its polls
and counts marble votes, Chelsea beat Liverpool 3-0, Hadjar
takes his first F1 pole, and the Sydney Sixers win the WBBL
title by one wicket. Every story happened, ended or was first
reported on 5 December; disputed items (Iran's tanker and
rescue-boat claims) carry CLAIM badges, a UTC timeline and a
numbered map place each story, and a DATE CHECK strip names
the big stories left out because they are not 5 December news.

`main.py` (Python 3, standard library only) validates the
shipped PNG against the contest limits and writes it to the
output directory. Two runs produce identical bytes.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
