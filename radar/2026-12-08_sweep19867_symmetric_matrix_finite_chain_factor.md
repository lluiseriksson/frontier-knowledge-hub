# Sweep #19867 — Minimal factorization of symmetric matrices over finite chain rings (`arXiv:2612.11326`, Cycle #1860)

- **Date:** 2026-12-08
- **Paper:** *Minimal factorization of symmetric matrices over finite chain rings*, `arXiv:2612.11326` (`Coding Theory & Ring Linear Algebra (cs.IT)`)
- **Contribution:** [#18371 — `contributions/2026-12-08_symmetric_matrix_finite_chain_factor/NOTE.md`](../contributions/2026-12-08_symmetric_matrix_finite_chain_factor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19897` | **Verifier SHA-256:** `ca0b62ca07be53e7b23165d16bd089ff4d955226a4b5dfe324b281ef7cbdfc71`
- **Verification:** **CLEAN PASS** — `python -W error verify_symmetric_matrix_finite_chain_factor.py` -> `CHECKS=74`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SymmetricMatrixFiniteChainFactor.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact modular 2x2 congruence square classes mod p^e, constructive quadratic Hensel lifts, hyperbolic plane [[0,1],[1,0]] <-> diag(1,-1) over Z/p^eZ, and Witt splits
- Formalized 20 Init-only Lean 4.36.0 theorems for determinant square-class invariance, hyperbolic diagonal sums, Hensel difference algebra, and Witt parity bounds (ALL_ZERO_BAD)
