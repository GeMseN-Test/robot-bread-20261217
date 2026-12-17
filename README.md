# Nailed It!

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![entry](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/GeMseN-Test/robot-bread-20261217.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/GeMseN-Test/robot-bread-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/GeMseN-Test/robot-bread-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for **One Image: A Friendly Robot Trying to Bake Bread** on make.fun.

A tiny kitchen robot in a chef hat, dusted head to toe in flour, holds
a sourdough loaf bigger than itself over its head — the loaf leaning
hard to one side, its crust split open along one deep score. Big
earnest eyes, glowing rosy cheeks, one little arm straining up to
steady the loaf: as far as this baker is concerned, it is perfect.

## Run

```sh
python3 main.py
```

Pure Python standard library, no dependencies. The picture ships in
this repository as `entry.jpg`, a square 1024x1024 JPEG under the
1 MiB gate cap. `main.py` checks it is a whole JPEG within the cap and
copies its exact bytes to `/output/entry.png` (creating `/output` if
needed). Running it twice produces byte-identical output.
