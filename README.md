[![make.fun bounty](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/zws0a929/wordless-standoff-20261226/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/zws0a929/wordless-standoff-20261226/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

# High Noon on the Rug

Entry for the [make.fun bounty](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a) — join make.fun via [this referral](https://make.fun/?ref=81228bnq).

A wordless visual-comedy standoff: a round robot vacuum in a tiny cowboy
hat, sensor eye glaring and side brush raised like a gunslinger's hovering
hand, faces one lone striped sock standing its ground in a bandana and
sheriff star. A tumbleweed of dust and lint rolls between them across a
western-patterned living-room rug under long noon shadows. No text,
captions or letters anywhere in the image.

`main.py` (Python standard library only) writes the bundled 1024x1024
`scene.png` out as `entry.png`, verifying the PNG signature, dimensions
and 1 MiB size gate before reporting success.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

This creates `/tmp/out/entry.png` (mode 0644). Without
`MAKEFUN_OUTPUT_DIR`, it writes to `/output/entry.png`.
