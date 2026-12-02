# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yvesngng/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yvesngng/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine in pure Python 3.13 stdlib: negamax alpha-beta with PVS, LMR, transposition table, killer moves and capture quiescence, searching to a fixed 30,000-node budget per move (never wall-clock, fully deterministic). Evaluation: material (man 100, king 200) plus piece-square tables (advancement, centre, back-rank guard) with endgame material scaling and tempo. Local practice results: ~1170 Elo on trial-0, above the checkers-lite baseline (~850).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 MAKEFUN_TRIAL_SEED=<trial-seed> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

---
