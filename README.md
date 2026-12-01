# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/GXX-GXF/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/GXX-GXF/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for the [make.fun](https://make.fun) bounty "Build the best tiny
checkers engine" (tiny-checkers-01-run-20261201).

`main.py` is a bitboard alpha-beta checkers engine in Python's standard
library: iterative deepening under a fixed node budget, a transposition
table, capture-ordered move ordering, capture quiescence, and a
material plus piece-square evaluation. Search budgets count nodes, never
the clock, so replays play the same moves.
