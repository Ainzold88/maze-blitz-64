# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ainzold88/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ainzold88/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact shortest-path solver for batches of up to 64 grid mazes. For each maze it returns the minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable.

## Approach

- **Flat padded grid**: each maze is stored as one flat `bytes` object with a `#` border, so neighbour lookups need no bounds checks.
- **C-speed visited map**: the blocked/open map is built with `bytes.translate`, one condition per neighbour instead of two.
- **Level-order BFS** with a plain list queue and head pointer (no `deque` overhead), exiting as soon as the exit is dequeued.
- **Zero-copy input**: the whole input file is read at once and split in C; the program reads `/input/<id>.in` and writes `/output/<id>.out` (falls back to stdin/stdout when `/input` is absent, for the public sample check).

## Run

```sh
python3 main.py
```

Entered on [make.fun](https://make.fun/?ref=0wy36rh6&utm_source=github&utm_medium=referral&utm_campaign=bounty-entry)
