# Sweep #17681 — Hybrid Exact-Quantum BQP Matrix Generation & QBI Max-Cut Decomposition (`arXiv:2612.07700`, Cycle #1454)

- **Date:** 2026-12-08
- **Paper:** *Decomposition for Binary Quadratic Problems: Combining Exact and Quantum Methods*, `arXiv:2612.07700` (`quant-ph`)
- **Contribution:** [#16534 — `contributions/2026-12-08_bqp_hybrid_quantum_decomposition/NOTE.md`](../contributions/2026-12-08_bqp_hybrid_quantum_decomposition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-17711` | **Lemma ID:** `LEM-2026-12-08-333316813`
- **Verification:** **CLEAN PASS** — exact Q rational QBI continuous relaxation equivalence & Table 1 verifier (SHA-256 `9bbf0ed6943695ed72e2df543ea85b682c2dbdd7d09cb49bc1dd7adb664d5396`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Proposition 1 equivalence: disjoint edge-cover QBI Max-Cut with global consistency `x_i^k = z_i` on overlap set `O` matches the global QUBO continuous relaxation.
- Exact rational cut bounds `0 <= x_i + x_j - 2*x_i*x_j <= 1` on `[0,1]^2` and binary equality `(x_i - x_j)^2` plus McCormick corner inequalities on `[0, M]^2`.
- Exact hybrid matrix-generation termination invariant: classical pricing verification preserves global optimality while reducing exact solver calls (e.g., Sonet `ins.18.v1`: 102 vs 292 calls).
