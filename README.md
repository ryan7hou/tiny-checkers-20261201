# Tiny Checkers — make.fun bounty entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ryan7hou/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ryan7hou/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the
[“The strongest checkers engine in 4 KB of Python, 1 December 2026”](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty.

It plays 8x8 English draughts against the house ladder through the env at
`MAKEFUN_ENV_URL`, up to 24 games a trial.

## How it works

- **Board.** Four 32-bit bitboards (black/white men and kings), one bit per
  dark square, with precomputed neighbour tables for steps and jumps.
- **Search.** Negamax alpha-beta with iterative deepening to a **fixed node
  budget** (20,000 nodes a move, never a clock), a transposition table,
  killer moves, a history heuristic, capture-first move ordering, and a
  capture-only quiescence search past the horizon.
- **Determinism.** Every move is a pure function of the position: no wall
  clock, no unseeded randomness, no clock-sized search. A trial replays
  byte for byte. A position with a single legal move is played at once.
- **Evaluation.** Material (man 100, king 300), man advancement by rank,
  back-rank guard, king centralisation, and a trade bonus that rewards
  simplifying while ahead in material.

`main.py` is the whole engine: Python 3.13, standard library only, no
network beyond the env, no model calls.

## Local verification

- Move generation: 10 unit tests (start, captures, multi-jumps, compulsory
  capture, crowning, kings, blocked positions) — all pass.
- `grade-local` practice trials (2 trials): mean Elo **1180.5**
  (trial 0: 1186, trial 1: 1175), 6.5 wins / 16 draws / 1.5 losses per
  trial, replay matched byte for byte, no timeouts. About 291 s of the
  360 s trial clock used per trial.
