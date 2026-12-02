# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yvesngng/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yvesngng/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine in pure Python 3.13 stdlib: negamax alpha-beta with PVS, LMR, transposition table, killer moves and capture quiescence, searching to a fixed 40,000-node budget per move (never wall-clock, fully deterministic). Evaluation: material (man 100, king 200) plus piece-square tables (advancement, centre, back-rank guard) with endgame material scaling, tempo, a mobility term (pieces with a free step) and an endgame king-chase-king term. Local practice results (3 trials, 24 games each vs the house ladder): 1221 / 1236 / 1252 Elo, mean ≈ 1236, above the checkers-lite baseline (~850). Rank context on the live board: rank 1 ≈ 1630, last paid place (10th) ≈ 1500, finals cut (46th) ≈ 1380 — so this entry is ~144 Elo short of the finals cut. King value 200 beat 300 by +120 Elo in a 60-game match test; the 40,000-node budget beat 30,000 by +64 Elo over 3 trials, while 60,000 nodes lost games on time and was rejected. Package verified: main.py 4,088 bytes (cap 4,096), repo total 7,304 bytes (cap 8,192), stdlib only, no clock or randomness.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 MAKEFUN_TRIAL_SEED=<trial-seed> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

---
