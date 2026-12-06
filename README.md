# news-image-20261206

`entry.png` is a 1024x1024 newspaper front page for Sunday 6 December 2026, laid out as a single broadsheet: the Hormuz tanker story across the top, three count tiles below it, four lower stories in two columns, and a short "Also today" strip at the foot.

`main.py` hands the image in. It finds `entry.png` next to itself rather than in the working directory, checks the PNG signature and that the IHDR says exactly 1024 by 1024, refuses anything over 1,048,576 bytes, then copies the bytes unchanged into the output directory and prints how many it wrote. Standard library only, no network, deterministic.

[![bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/AdityaPratama0/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard)
[![reward](https://make.fun/badge/news-image-20261206/AdityaPratama0/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

## Run it

```
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
