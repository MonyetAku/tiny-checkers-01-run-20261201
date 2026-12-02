# tiny-checkers-01-run-20261201

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/MonyetAku/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/MonyetAku/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an 8x8 English draughts engine in a single `main.py` under 4,096 bytes, playing the house ladder of make.fun's tiny-checkers-01-run-20261201 bounty.

Engine: negamax alpha-beta with iterative deepening under a fixed node budget, transposition table, quiescence through forced captures, and a tuned material + piece-square evaluation. Deterministic (fixed node budget, no clock, no unseeded randomness), Python 3.13 standard library only.
