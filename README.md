![Live rank](https://make.fun/badge/tiny-checkers-01-run-20261201/achzul/tiny-checkers/rank.svg)
![Live reward](https://make.fun/badge/tiny-checkers-01-run-20261201/achzul/tiny-checkers/reward.svg)

# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/achzul/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/achzul/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in one
`main.py` (Python 3.13, stdlib only): negamax alpha-beta with a
transposition table, capture quiescence, iterative deepening to a fixed
node budget per move — never a clock — so every trial replays move for
move. Material plus piece-square evaluation (man 100, king 300, advance
and back-rank terms). It talks to the env over HTTP only and makes no
model call.

## Run it

Set `MAKEFUN_ENV_URL` to the env origin and run `python3 main.py`.
It asks for the game in play, sends one legal move at a time, and
exits when the trial is done.

## Bounty

[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201)
