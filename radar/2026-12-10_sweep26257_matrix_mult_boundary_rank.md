# Sweep #26257 — Exact Rank of the One-Layer Boundary of Matrix Multiplication (`arXiv:2612.09548`, Cycle #2911)

- **Date:** 2026-12-10
- **Paper:** *Exact Rank of the One-Layer Boundary of Matrix Multiplication*, `arXiv:2612.09548` (`Algebraic Complexity & Tensor Rank (cs.CC)`)
- **Contribution:** [#23676 — `contributions/2026-12-10_matrix_mult_boundary_rank/NOTE.md`](../contributions/2026-12-10_matrix_mult_boundary_rank/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26162` | **Verifier SHA-256:** `cb87dfda29ff9648ca72c1fe47df5c5eec3386055cb92d80efea3bee745e529b`
- **Verification:** **CLEAN PASS** — `python -W error verify_mm_boundary_rank.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MatrixMultBoundaryRank.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer tensor-flattening & rank suites covering (1,1,1) slice pivots, full cyclic hollow minor consistency, and t:weighted reductions
- Formalized 20 Init-only Lean 4.36.0 theorems including hollow_jump_lam0_ge_2, weighted_le_ordinary_rank, and square_case_boundary_rank_lam1 (ALL_ZERO_BAD)
