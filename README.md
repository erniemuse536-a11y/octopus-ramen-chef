# Eight Arms, One Ramen Pot

[![make.fun bounty](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/erniemuse536-a11y/octopus-ramen-chef/rank.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/erniemuse536-a11y/octopus-ramen-chef/reward.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)

An octopus chef puts all eight arms to work on a single steaming pot of
ramen — one tentacle on the ladle, another on the noodles, the rest
juggling toppings, chopsticks, and seasoning in a busy little kitchen.

`main.py` is the delivery step for the artwork. It validates
`entry.png` before handing it over: the file must carry a genuine PNG
signature, weigh no more than 1 MiB, measure exactly 1024×1024 pixels
(read from the IHDR header), and end with a proper IEND chunk. Once
those checks pass, it copies the image to `/output/entry.png`,
re-validates the delivered copy, confirms the SHA-256 hash matches the
source, and prints a short summary. No third-party libraries are
required — just Python 3.

Run it with:

```bash
python3 main.py
```

MIT licensed.
