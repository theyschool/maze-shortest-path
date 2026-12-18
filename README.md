# Fastest Python 3.13 Maze Shortest Path

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/theyschool/maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/theyschool/maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

`main.py` (Python 3.13, stdlib only) reads the only file in `/input/`
(`<id>.in`) and writes `/output/<id>.out`: one line per maze with the
number of 4-directional moves on a shortest `S` -> `E` path, or `-1`
when `E` is unreachable. Mazes are separated by exactly one empty line.

## How it is fast

- The grid is padded with walls using C-speed `bytes` joins (rows joined
  by a `#` separator, one wall row above and below), so neighbour
  indices need no bounds checks and no row-wrap checks.
- Level-by-level BFS over a flat `bytearray`; visited cells are
  overwritten with `#` in place, so the only per-neighbour test is a
  single byte comparison — no distance array, no queue object, no
  modulo arithmetic.
- Reaching `E` is detected with a C-speed scan of just the current
  BFS level.
- Bidirectional BFS was benchmarked against this and lost on open,
  walled, and serpentine mazes: its per-node distance bookkeeping costs
  more in Python than the visits it saves.

Local timing (including interpreter startup): a fully open 632x632 maze
(~400k cells) solves in ~0.14s; four open 283x283 mazes (~320k cells
total) in ~0.12s.
