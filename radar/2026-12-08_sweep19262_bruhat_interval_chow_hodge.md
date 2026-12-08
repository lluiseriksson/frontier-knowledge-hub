# Sweep #19262 — Bruhat-Interval Chow Rings, Coxeter Chow Hilbert Series & Combinatorial Invariance (`arXiv:2612.10756`, Cycle #1700)

- **Date:** 2026-12-08
- **Paper:** *Chow rings and Hodge theory of Bruhat intervals*, `arXiv:2612.10756` (`Combinatorics, Algebraic Geometry & Representation Theory (math.CO, math.AG)`)
- **Contribution:** [#17871 — `contributions/2026-12-08_bruhat_interval_chow_hodge/NOTE.md`](../contributions/2026-12-08_bruhat_interval_chow_hodge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19292` | **Lemma ID:** `LEM-2026-12-08-333317059`
- **Verification:** **CLEAN PASS** — python -W error verify_bruhat_interval_chow_hodge.py -> CHECKS=214/214, OVERALL: ALL PASS; lean -DwarningAsError=true BruhatIntervalChowHodge.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `12d351bd3ab292564696aa78e8a6ffff1daba86e574ad41b3718ec78ce1790ca`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Fraction verification across all Bruhat intervals in S_3 and S_4 proving Coxeter Chow polynomials H_{u,v} = (-Rhat^{-1})_{u,v} match directed reflection-path degree sums, palindromicity, and unimodality
Exact check of ample cone concavity ratios (a_z - a_x)/(h_z - h_x) > (a_y - a_z)/(h_y - h_z) and odd-degree signature vanishing H_{u,v}(-1) = 0 from Poincare duality / Hard Lefschetz
Formalized pathDeg saturated chain reduction, odd-degree palindromic cancellation, Hard Lefschetz mid-degree bounds, and Hodge-Riemann sign parity across 20 Lean 4.36.0 theorems
