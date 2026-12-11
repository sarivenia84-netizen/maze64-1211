# Iteration log (local measurements, laptop-class machine)

- v1 (parent draft, flat bytearray BFS, quoted content, recorded session 6186bafe):
  ex1 0.026s, ex2 0.025s, p1-practice (212k cells) 0.036-0.044s; synthetic worst cases:
  39 serpentine mazes 0.027s, 37 dense 0.016s, 19 open 120x120 0.051s. All 3 examples MATCH.
- v2 (bidirectional BFS attempt): meeting detection complexity for no measured win — dropped.
- v3 (micro-opts: read probe byte once into local, res.append alias, recorded session 6d182794):
  p1-practice 0.041s, serpentine 0.028s, dense 0.016s, open 0.054s. All 3 examples MATCH.
- FINAL (agent-authored in recorded session 6a880ffa, 2 writes + 8 edits):
  ex1 0.013s, ex2 0.013s, p1-practice 0.036s, fuzz 43 mazes (incl. 2x120/120x2/2x2 corridors,
  20 unreachable) vs independent set-BFS: all MATCH.

Selected: FINAL (session 6a880ffa) — fastest measured, correct on every local test.
Local margins: practice test ~0.04s vs the 0.75s per-test cap; grader ~4x slower still ~0.2s.
