# Minimal factorization of symmetric matrices over finite chain rings (`arXiv:2612.11326`)

- **Cycle:** `#1860` | **Contrib:** `#18371` | **Sweep:** `#19867`
- **Opportunity ID:** `OPP-2026-12-08-19897`
- **Domain:** `Coding Theory & Ring Linear Algebra (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_symmetric_matrix_finite_chain_factor.py`](./verify_symmetric_matrix_finite_chain_factor.py) — `CHECKS=74`, `OVERALL: ALL PASS`, `CERT_SHA256=ca0b62ca07be53e7b23165d16bd089ff4d955226a4b5dfe324b281ef7cbdfc71`
- **Lean 4.36.0 Module:** [`lean/SymmetricMatrixFiniteChainFactor.lean`](./lean/SymmetricMatrixFiniteChainFactor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Classifies symmetric congruence forms over odd finite chain rings T=D/(m^e), Witt orthogonal splits, hyperbolic diagonalizations, and Hensel congruence lifts A=PBP^T.

- Verified exact modular 2x2 congruence square classes mod p^e, constructive quadratic Hensel lifts, hyperbolic plane [[0,1],[1,0]] <-> diag(1,-1) over Z/p^eZ, and Witt splits
- Formalized 20 Init-only Lean 4.36.0 theorems for determinant square-class invariance, hyperbolic diagonal sums, Hensel difference algebra, and Witt parity bounds (ALL_ZERO_BAD)
