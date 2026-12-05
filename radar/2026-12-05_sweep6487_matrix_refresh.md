# Sweep #6487 — Leakage-Resilient Computation Via GL(n, F_2) Matrix Refreshing (`arXiv:2611.04876`, Cycle #455)

- **Date:** 2026-12-05
- **Paper:** *Leakage-Resilient Computation via Matrix Refreshing*, `arXiv:2611.04876` (`cs.CR`)
- **Contribution:** [#6274 — `contributions/2026-12-05_matrix_refresh/NOTE.md`](../contributions/2026-12-05_matrix_refresh/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6512` | **Lemma ID:** `LEM-2026-12-05-333315815`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `830e1e53658f8f95f35bcea3fe558ca1cfe5d64614a30e5054c970096cee04d5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated all 6 elements of GL(2,2) and 168 of GL(3,2), verifying secret preservation, exact fiber sizes (3,6) and (21,28), and uniform orbit hitting under random M.
Checked Lemma lem:refresh-Gram-variance off-diagonal pair covariances and exact variance identity eq:invertible-Gram-identity over GL(3,2) (var=100718/1620675) and GL(2,2) in pure Q.
Confirmed Lemma lem:disc identity Gap = AvSign/(2*p0*p1) and discrepancy <= 9/(N-2) ||u||_2^2 ||v||_2^2 for n=3 plus constructive Nat proofs and 20 zero-axiom Lean 4.36.0 theorems.
