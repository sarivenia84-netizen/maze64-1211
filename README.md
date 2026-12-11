[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/sarivenia84-netizen/maze64-1211/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/sarivenia84-netizen/maze64-1211/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

`main.py` reads the batch in `/input/<id>.in` and writes one minimum-step
answer per maze to `/output/<id>.out` (`-1` when unreachable), tuned for the
least CPU time.

Design:
- raw-byte parse of the whole test file (no per-char Python loop over walls);
  each row is translated in one C-level call and appended to a padded flat
  `bytearray` grid (a wall ring around every maze, so the BFS needs no bounds
  checks);
- BFS from `S` over flat indexes with four neighbor probes per cell
  (`u±1`, `u±stride`), all on one `bytearray` — no tuples, no dicts, no sets;
- cells are marked visited by writing the wall byte back, so the visited
  structure is the grid itself (zero extra memory traffic);
- early exit the instant `E` is discovered (open grids stop far short of a
  full scan), frontier lists reused per level;
- unreachable `E` costs one exhaustive pass over the open cells, then `-1`.

Exactness verified: all 3 public examples byte-identical to the kit's
reference outputs, plus 30 random mazes (open / 30% / 45% wall densities,
2..120 rows and columns, reachable and unreachable) against an independent
set-based BFS — 0 mismatches. Practice test p1-practice (~212k cells) runs
in ~0.04 s wall locally, well under the 0.75 s cap.
