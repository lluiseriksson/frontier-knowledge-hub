# Line-All-Even Sets in All Dimensions (`arXiv:2612.11566`)

Pure-stdlib exact discrete geometry verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of affinely spanning line-all-even sets in $\mathbb{R}^d$ (arXiv:2612.11566):

- Exhaustive check of all lines through the 8-point planar all-even set $S_8$, the 5-point lifting set $K = \{-16, -9, 9, 12, 16\}$ (even ratio multiplicity + empty collinear cross-ratio intersection), and all lines through the 40-point integer lift $\widehat P \subset \mathbb{Z}^3$.
- Dimensional growth $8 \cdot 5^{d-2}$ ($d \ge 2$) and planar all-even completion $14n + 8$.

## Files
- `verify_line_all_even_sets.py` — pure-stdlib exact integer line-parity verifier.
- `lean/LineAllEvenSets.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
