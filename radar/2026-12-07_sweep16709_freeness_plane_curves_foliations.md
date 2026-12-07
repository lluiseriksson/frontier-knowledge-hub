# Sweep #16709 — Plane-Curve Freeness, Tjurina Bounds & Foliation Syzygies (`arXiv:2612.07904`, Cycle #1372)

- **Date:** 2026-12-07
- **Paper:** *Freeness of Plane Curves and Singular Schemes of Foliations*, `arXiv:2612.07904` (`math.AG`)
- **Contribution:** [#15632 — `contributions/2026-12-07_freeness_plane_curves_foliations/NOTE.md`](../contributions/2026-12-07_freeness_plane_curves_foliations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16739` | **Lemma ID:** `LEM-2026-12-07-333316731`
- **Verification:** **CLEAN PASS** — 2746/2746 exact Fraction & Q[x,y,z] symbolic Jacobian syzygy & Tjurina checks pass (SHA-256 `e9fdd5bfd549f39bd95ea08896e136d5dd4bef8b57db7259427d4e06ab8a90d1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact algebraic equivalence of du Plessis-Wall thm:dPW, eq:global-tau, and Corollary bound_tiju (eq:tauformula) across d=2..15, D, and d_1.
- Verified Lemma lem:syz symbolically in Q[x,y,z] checking Euler derivation E(f)=d*f and nontrivial shifted Jacobian syzygies X' = X - (g/d)*E with X'(f)=0 identically.
- Verified both free line arrangements xyz(x^k - y^k) (k=1,2,3) and degree-2 weighted foliations on cuspidal cubics plus 20 zero-axiom constructive Lean 4.36.0 theorems.
