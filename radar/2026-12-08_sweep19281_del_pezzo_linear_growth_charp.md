# Sweep #19281 — Linear Growth Approximation for Cubic & Quartic del Pezzo Fibrations in Char p (`arXiv:2612.11080`, Cycle #1719)

- **Date:** 2026-12-08
- **Paper:** *On the linear growth conjecture for del Pezzo fibrations*, `arXiv:2612.11080` (`Arithmetic Geometry, del Pezzo Fibrations & Manin Conjecture (math.AG, math.NT)`)
- **Contribution:** [#17890 — `contributions/2026-12-08_del_pezzo_linear_growth_charp/NOTE.md`](../contributions/2026-12-08_del_pezzo_linear_growth_charp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19311` | **Lemma ID:** `LEM-2026-12-08-333317078`
- **Verification:** **CLEAN PASS** — python -W error verify_del_pezzo_linear_growth_charp.py -> CHECKS=77/77, OVERALL: ALL PASS; lean -DwarningAsError=true DelPezzoLinearGrowthCharP.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `969f5b51ecf3aeb2cae19ea49d769d8b7a3b045f336ec169ac331345eea94ff3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Lorentzian Picard-lattice enumeration on Bl_r P^2 confirming all (-1)-curve counts (1, 3, 6, 10, 16, 27 for d=8..3), cubic 10-intersecting/16-skew & quartic 5-intersecting/10-skew incidences
Exact enumeration of orthogonal Weyl root systems K_X^perp: 72 (E_6), 40 (D_5), 20 (A_4), 8 (A_2 + A_1), plus positive-char p >= 11 anticanonical degree & height exponent bounds
Formalized anticanonical degree positivity 1 <= 9 - r, cubic/quartic K_X^2 = 3, 4, E_6/D_5 root decompositions, and q^h strict monotonicity across 20 Lean 4.36.0 theorems
