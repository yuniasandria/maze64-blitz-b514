# maze64-blitz-b514

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yuniasandria/maze64-blitz-b514/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yuniasandria/maze64-blitz-b514/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional bitboard BFS maze solver: each maze becomes one big integer
(one bit per cell, newline as the padding column), both frontiers expand
by integer shifts, and corridor-heavy mazes route to a flat padded-grid
BFS. Reads a batch of mazes and writes the shortest S-to-E step count
per maze, or -1 when unreachable.

## Run it

```sh
python3 main.py
```

In grading it reads the only file in `/input` and writes the matching
file in `/output`. With no `/input` directory it reads standard input
and writes standard output, so the public sample works as a pipe.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6cmdpsm5&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
