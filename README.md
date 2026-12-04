# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mokoooo/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mokoooo/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4 KB of Python: alpha-beta search with a
fixed node budget and a compact evaluation (material, advancement,
mobility). Standard library only; no model calls; deterministic replays
(moves derive from the position and MAKEFUN_TRIAL_SEED only).

Runs as `python3 -P -s main.py` and plays the house env at
MAKEFUN_ENV_URL (POST /game, POST /move).
