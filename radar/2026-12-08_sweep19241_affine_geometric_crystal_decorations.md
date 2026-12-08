# Sweep #19241 — Heap-Poset Decoration Functions, Birational Verma Relations & Level-s KR Polytopes (`arXiv:2612.08517`, Cycle #1679)

- **Date:** 2026-12-08
- **Paper:** *Decoration functions for affine geometric crystals associated to cominuscule representations*, `arXiv:2612.08517` (`Quantum Groups, Geometric Crystals & Combinatorial Representation Theory (math.QA, math.RT)`)
- **Contribution:** [#17850 — `contributions/2026-12-08_affine_geometric_crystal_decorations/NOTE.md`](../contributions/2026-12-08_affine_geometric_crystal_decorations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19271` | **Lemma ID:** `LEM-2026-12-08-333317038`
- **Verification:** **CLEAN PASS** — python -W error verify_affine_geometric_crystal_decorations.py -> CHECKS=97/97, OVERALL: ALL PASS; lean -DwarningAsError=true AffineGeometricCrystalDecorations.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `180d9aaff18fdb4341920c4f4190fd9281e1e06cb3abf501ba344ed6b40a5c33`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Fraction verification of Schubert-cell rational C^x actions e_i^c, eps_i, gamma_i, phi_i, crystal group laws, scaling weights (c^2, c^{-1}, c), and type A_3 & B_2 Verma braid relations
Exact verification of Theorem th:main decoration identity f(e_i^c(x)) - f(x) = (c-1)/hat_eps_i(x) + (c^{-1}-1)/hat_phi_i(x) for f(x)=x_1/t + sum_{p<.q} x_q/x_p + 1/x_l over minuscule Hasse heaps A_2..A_5
Exact ultra-discretization polytope integer point enumeration verifying MacMahon/Weyl KR crystal dimension B^{r,s} for arbitrary dilation level s alongside 20 Lean 4.36.0 theorems
