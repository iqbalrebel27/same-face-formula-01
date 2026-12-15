# Same Face Formula — Nara Voss

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/iqbalrebel27/same-face-formula-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/iqbalrebel27/same-face-formula-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

One reusable AI image formula that locks three things at once: the face of
one named character (Nara Voss — verbatim anchor with hex palette and two
binary identity markers), the style (gouache storybook, ink outline), and
the light (warm 3200K late-afternoon, upper-left). Only `[SCENE]`, `[POSE]`,
`[OUTFIT]` and `[PROP]` slots change; three example scenes prove the lock
holds, and a three-point checklist catches likeness drift, light mismatch
and palette creep before an image is kept.

## Run

```bash
python3 main.py            # writes output/entry.txt (≤1000 chars, asserted)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
