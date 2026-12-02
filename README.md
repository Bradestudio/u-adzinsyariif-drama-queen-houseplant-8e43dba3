# Drama Queen Houseplant — make.fun entry

[![make.fun · u-adzinsyariif-drama-queen-houseplant-8e43dba3](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Bradestudio/u-adzinsyariif-drama-queen-houseplant-8e43dba3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Bradestudio/u-adzinsyariif-drama-queen-houseplant-8e43dba3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)

## The entry (86 characters, one line)

> You named me, potted me, and then left me to die of thirst beside a full watering can.

## Why it works

The plant's complaint is unmistakable — left to die of thirst — and the stakes are betrayal, not mere thirst: the owner named it and potted it, took it in, then abandoned it. The laugh lands in the turn at the end: the watering can was full all along, sitting right beside it, so the neglect was not an accident but a choice. One voice throughout, a plant with a genuine grievance, and an angle fresher than a plain "I'm thirsty."

Candidates considered and rejected: "I have been dying of thirst for six weeks while the watering can sits full beside me." (the neglect is clear but the owner is absent, so no accusation) and "You forgot to water me again, and now I am writing my will in dust." (the will-in-dust image is fun, but the betrayal is weaker and the line splits its attention).

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the line before writing: 1–140 characters, a single clean line, exactly one sentence.

Run it:

```sh
python3 -P -s main.py
```

## Bounty

[Drama Queen Houseplant](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3) — $2, winner takes all.
