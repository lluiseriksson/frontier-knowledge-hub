# Sweep #11920 — Relative Higher Index Theory on Roe Quotients and PSC at Infinity (`arXiv:2509.23380`, Cycle #1033)

- **Date:** 2026-12-06
- **Paper:** *Relative higher index theory on quotients of Roe algebras and positive scalar curvature at infinity*, `arXiv:2509.23380` (`Operator Algebras, Coarse Geometry & Positive Scalar Curvature`)
- **Contribution:** [#11189 — `contributions/2026-12-06_guo_wang_zhang_relative_roe_psc/NOTE.md`](../contributions/2026-12-06_guo_wang_zhang_relative_roe_psc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11950` | **Lemma ID:** `LEM-2026-12-06-333316392`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_guo_wang_zhang_relative_roe_psc.py`, `-W error`, 26 checks: exact finite-propagation Roe ideal composition & Cholesky Lichnerowicz spectral gap checks) + Lean 4.36.0 (`GuoWangZhangRelativeRoePsc.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1ed3c1a78d2ecd433bed300a4b9423c8a70798ed043f4fc82208f1df6d1d4284`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Relative Higher Index Obstructions at Infinity (Thms. A, D, E): establishes vanishing of quotient indices under PSC and resolves relative coarse Baum-Connes for RFCE spaces.
- Maximal Coarse Baum-Connes for Product Spaces (Cor. I): deduces maximal coarse Baum-Connes for finite products of fibred coarsely embeddable spaces.
