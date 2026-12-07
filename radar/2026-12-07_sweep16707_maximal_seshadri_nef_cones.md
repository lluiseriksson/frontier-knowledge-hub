# Sweep #16707 — Maximal Multipoint Seshadri Constants & 3-Fold Nef Polyhedrality (`arXiv:2612.07738`, Cycle #1370)

- **Date:** 2026-12-07
- **Paper:** *Maximal multipoint Seshadri constants and non-polyhedral nef cones*, `arXiv:2612.07738` (`math.AG`)
- **Contribution:** [#15630 — `contributions/2026-12-07_maximal_seshadri_nef_cones/NOTE.md`](../contributions/2026-12-07_maximal_seshadri_nef_cones/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16737` | **Lemma ID:** `LEM-2026-12-07-333316729`
- **Verification:** **CLEAN PASS** — 970/970 exact Fraction Okounkov simplex invariance, P^3 (r<=8) & (P^1)^3 (r<=6) checks pass (SHA-256 `f7c79efeb7d7cac0bf142f8694f8a05956fc59afae6fb78d94bd1b05a4dcb759`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Lemma lem:flag Okounkov simplex P_0 = Delta(1/q,...,1/q, q^(n-1)L^n) volume invariance across n=2..8 and q=1..12.
- Verified exact 3-fold polyhedrality thresholds (-K)^3 = 64 - 8r >= 0 iff r <= 8 for Bl_r(P^3) and 48 - 8r >= 0 iff r <= 6 for Bl_r((P^1)^3).
- Verified exact rational Nagata-Seshadri ceiling comparisons and GL_3(Z) unimodular shear invariance (lem:unimodular) plus 20 zero-axiom constructive Lean 4.36.0 theorems.
