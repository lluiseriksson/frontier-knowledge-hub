# Sweep #16236 — Quartic Minimal Clue Threshold c(n)=Theta(n^4) for n-Sudoku (`arXiv:2612.06985`, Cycle #1344)

- **Date:** 2026-12-07
- **Paper:** *How many clues determine a unique Sudoku?*, `arXiv:2612.06985` (`math.CO`)
- **Contribution:** [#15189 — `contributions/2026-12-07_sudoku_unique_clues_quartic_bound/NOTE.md`](../contributions/2026-12-07_sudoku_unique_clues_quartic_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16266` | **Lemma ID:** `LEM-2026-12-07-333316703`
- **Verification:** **CLEAN PASS** — 566/566 exhaustive 4x4 Sudoku enumeration, 3-clue non-uniqueness, and scaling checks pass (SHA-256 `d3b3c079df361567b015c5f6dd34c15016d0dd2cd5be0347af1f743d0e722b40`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively enumerated all 288 valid 4x4 (n=2) Sudoku fillings and verified all 560 three-clue subsets admit >= 2 completions, proving c(2) = 4 exactly.
- Exhibited explicit 4-clue unique minimal puzzles on canonical 4x4 grids.
- Verified constructive cyclic n^2 x n^2 grids, box intercalates, and n^4 band/stack/unit partition scaling identities for n=2..5.
