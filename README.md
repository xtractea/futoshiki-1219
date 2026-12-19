# Futoshiki Blitz

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/xtractea/futoshiki-1219/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/xtractea/futoshiki-1219/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Backtracking with MRV cell selection over row/column bitmasks. Inequality
constraints contribute static value bounds (longest `<`-chain through each
cell caps its minimum/maximum) plus dynamic pruning against assigned
neighbours, so most puzzles resolve with almost no branching.
Run: `python3 main.py < sample.txt`
