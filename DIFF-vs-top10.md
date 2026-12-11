# DIFF vs top entries (blind — sources withheld; taken from public titles/scores)

Top-listed passing entries (titles): "Bitset BFS Maze Blitz", "Bidirectional Blitz" (43800),
"Bitset bidirectional BFS maze solver" (32900), "Flat Grid BFS Blitz" (87100), "64-Maze Blitz
hybrid solver", best visible score 450000.

Visible differences of this entry:
1. FILE-based I/O only (the rules say entries read/write /input, /output; the listing's stdin
   sample is a trap) — an entry that prints to stdout writes no output in grading.
2. Flat padded bytearray grid with a wall ring (stride C+2): four direct integer probes per
   cell, no bounds checks, no tuples/dicts/sets, visited = the grid itself (wall byte rewrite).
3. Raw-byte parsing: per-row C-level translate, integer reader over bytes; no per-char Python
   loop over the grid.
4. Early exit the instant E is first discovered (open grids stop far short of a full scan);
   level-by-level frontier lists with aliased append.
