# Futoshiki Blitz

Backtracking with MRV cell selection over row/column bitmasks. Inequality
constraints contribute static value bounds (longest `<`-chain through each
cell caps its minimum/maximum) plus dynamic pruning against assigned
neighbours, so most puzzles resolve with almost no branching.
Run: `python3 main.py < sample.txt`
