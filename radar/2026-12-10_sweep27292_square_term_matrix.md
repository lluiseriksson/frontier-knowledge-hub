# Sweep #27292 — Undecidability of the Square Term Matrix Problem (`arXiv:2612.09162`, Cycle #3056)

- **Date:** 2026-12-10
- **Paper:** *Undecidability of the Square Term Matrix Problem*, `arXiv:2612.09162` (`Logic & Computational Complexity (math.LO; cs.CC)`)
- **Contribution:** [#24571 — `contributions/2026-12-10_square_term_matrix/NOTE.md`](../contributions/2026-12-10_square_term_matrix/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27197` | **Verifier SHA-256:** `83b09c52b93280235a0b377bcb3d54cd4e6ffdc3870402366f9830f590abfa06`
- **Verification:** **CLEAN PASS** — `python -W error verify_square_term_matrix.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SquareTermMatrix.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-algebraic suites confirming C triple bijectivity on Z/3Z^3, affine F_5 determinant separation, and marker map M bijection on Z/5Z^3
- Formalized 20 Init-only Lean 4.36.0 theorems including cramer_x_elimination, cramer_y_elimination, and det_multiplicative_scalar (ALL_ZERO_BAD)
