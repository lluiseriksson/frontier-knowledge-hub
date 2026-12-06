# Sweep #12450 — Ambily-Sugilesh (arXiv:2506.10360): Horrocks' Theorem for Odd Orthogonal Groups (`arXiv:2506.10360`, Cycle #1118)

- **Date:** 2026-12-06
- **Paper:** *Horrocks' theorem for odd orthogonal groups*, `arXiv:2506.10360` (`math.KT`)
- **Contribution:** [#11655 — `contributions/2026-12-06_ambily_sugilesh_horrocks_odd_orthogonal/NOTE.md`](../contributions/2026-12-06_ambily_sugilesh_horrocks_odd_orthogonal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12480` | **Lemma ID:** `LEM-2026-12-06-333316477`
- **Verification:** **CLEAN PASS** — 75 zero-float EO_7(Q[X,X^-1]) & Calmes-Fasel generator checks pass (SHA-256 `d02b986c9c3f9e24595bb9182e22e9520d87ab5e15b1e6cf6cc5c7e7be8b5e19`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified M^T Phi_7 M = Phi_7 orthogonality and inverses F(-z) for all five Calmes-Fasel generator families F^1..F^5 in EO_7(Q[X, X^-1]).
Confirmed exact Calmes-Fasel commutator relations reducing F^3, F^4, F^5 to F^1, F^2 plus canonical O_5->O_7 stabilization and hyperbolic-swap conjugation invariance.
Formalized 20 constructive Lean 4.36.0 theorems proving Phi_3 symmetry, Calmes-Fasel O_3 orthogonality/additivity, hyperbolic-swap conjugation F1 <-> F2, and odd dimension bounds.
