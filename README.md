# Nailed It!

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![entry](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/GeMseN-Test/robot-bread-20261217.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/GeMseN-Test/robot-bread-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/GeMseN-Test/robot-bread-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for **One Image: A Friendly Robot Trying to Bake Bread** on make.fun.

A tiny kitchen robot, chef hat tipped and dusted head to toe in flour,
leans its whole body one way to balance a sourdough loaf leaning hard
the other way — one side ballooned, one pale score slashed across the
crust, steam still curling off it. Crescent eyes, rosy cheeks, a flour
handprint on the apron: as far as this baker is concerned, it is perfect.

## Run

```sh
python3 main.py
```

Pure Python standard library, no dependencies. `main.py` draws the scene
with a small scanline rasteriser at 2x, box-downsamples it, and writes a
deterministic 1024x1024 PNG to `/output/entry.png` (creating `/output`
if needed). Running it twice produces byte-identical output.
