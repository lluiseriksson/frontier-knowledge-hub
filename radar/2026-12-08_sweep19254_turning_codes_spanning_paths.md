# Sweep #19254 — Spanning-Path Turning Code Frequencies, Convex Hull Peeling & Zigzag Asymmetry (`arXiv:2612.11185`, Cycle #1692)

- **Date:** 2026-12-08
- **Paper:** *Turning Codes of Spanning Paths in Point Sets*, `arXiv:2612.11185` (`Discrete & Computational Geometry (math.CO, cs.CG)`)
- **Contribution:** [#17863 — `contributions/2026-12-08_turning_codes_spanning_paths/NOTE.md`](../contributions/2026-12-08_turning_codes_spanning_paths/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19284` | **Lemma ID:** `LEM-2026-12-08-333317051`
- **Verification:** **CLEAN PASS** — python -W error verify_turning_codes_spanning_paths.py -> CHECKS=97/97, OVERALL: ALL PASS; lean -DwarningAsError=true TurningCodesSpanningPaths.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `de7e8db844014d623128bcb4031517aa7263d38c348e489b1eb65b959d87d6e8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive integer-determinant permutation enumeration for convex n-gons (n=4..7), verifying exact n zigzag paths, >=n(n-2) non-zigzag realizations, and sum=n!
Constructive convex-hull Peeling Lemma verification across all 2^5=32 codes on a non-convex 7-point set plus wheel 2(n-1) zigzag count and strict general-position 8-point asymmetry (L=52 vs R=56)
Formalized mirrorCode involution, orientation determinant reversal negation, and even-path decomposition counts across 20 Lean 4.36.0 theorems
