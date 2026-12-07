# Cycle #1344 — How Many Clues Determine a Unique Sudoku?

- **Source:** [arXiv:2612.06985](https://arxiv.org/abs/2612.06985) (`math.CO`)
- **Authors:** Jingqi Li
- **Scope:** Exhaustive zero-float verification of all 288 valid $4 \times 4$ ($n=2$) Sudoku grids, non-uniqueness across all $\binom{16}{3} = 560$ triples of clues ($c(2) = 4$), explicit 4-clue unique witnesses, cyclic $n^2 \times n^2$ fillings and intercalate switching grids ($n=2..5$), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_sudoku_unique_clues_quartic_bound.py`](verify_sudoku_unique_clues_quartic_bound.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`SudokuUniqueCluesBound.lean`](lean/SudokuUniqueCluesBound.lean)
