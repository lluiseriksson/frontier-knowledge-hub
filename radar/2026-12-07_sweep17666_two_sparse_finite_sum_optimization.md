# Sweep #17666 — Two-Sparse Finite-Sum Optimization (`arXiv:2612.06765`, Cycle #1439)

- **Date:** 2026-12-07
- **Paper:** *Two-Sparse Finite-Sum Optimization*, `arXiv:2612.06765` (`cs.DS`)
- **Contribution:** [#16519 — `contributions/2026-12-07_two_sparse_finite_sum_optimization/NOTE.md`](../contributions/2026-12-07_two_sparse_finite_sum_optimization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17696` | **Lemma ID:** `LEM-2026-12-07-333316798`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Fraction 2-sparse Hessian & Schur complement verifier (SHA-256 `2e3d2304901d57d9871f0e69920247b9c746e168f57ff11cadc20bad68b036f6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Achieved randomized O_tilde((d sqrt(n) + n) polylog(Gamma R / delta)) runtime for 2-sparse convex finite-sum optimization via direct epigraph barrier access.
Designed robust IPM with dynamic 2-sparse spectral sparsifiers and asymmetric sampling on graphical Schur complements, also yielding deterministic rank-O(1) ERM in N^omega time.
Improved delta-approximate convex generalized flow from O(|E|^2) to O_tilde((|V| sqrt(|E|) + |E|) log(W/delta)) time.
