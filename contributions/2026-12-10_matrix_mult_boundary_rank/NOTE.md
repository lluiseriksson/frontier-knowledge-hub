# Exact Rank of the One-Layer Boundary of Matrix Multiplication (`arXiv:2612.09548`)

- **Cycle:** `#2911` | **Contrib:** `#23676` | **Sweep:** `#26257`
- **Opportunity ID:** `OPP-2026-12-10-26162`
- **Domain:** `Algebraic Complexity & Tensor Rank (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_mm_boundary_rank.py`](./verify_mm_boundary_rank.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cb87dfda29ff9648ca72c1fe47df5c5eec3386055cb92d80efea3bee745e529b`
- **Lean 4.36.0 Module:** [`MatrixMultBoundaryRank.lean`](./MatrixMultBoundaryRank.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact tensor rank R_F(Sh_lam) = ab + bc + ca + d + 1_{lam=0, min(a,b,c)>=2} t:ordinary, weighted matrix rank generalizations t:weighted, hollow completion jumps p:hollow, and one-leg slice rank 3n+1.

- Verified 3 exact integer tensor-flattening & rank suites covering (1,1,1) slice pivots, full cyclic hollow minor consistency, and t:weighted reductions
- Formalized 20 Init-only Lean 4.36.0 theorems including hollow_jump_lam0_ge_2, weighted_le_ordinary_rank, and square_case_boundary_rank_lam1 (ALL_ZERO_BAD)
