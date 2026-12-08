# Sweep #19304 — Augmented Drift Spanning & Rough Gronwall Control for Feynman-Kac Densities (`arXiv:2612.08064`, Cycle #1742)

- **Date:** 2026-12-08
- **Paper:** *Probability density with respect to Lebesgue measure for the solution of the rough Feynman-Kac equation with Brownian input via Malliavin calculus*, `arXiv:2612.08064` (`Stochastic Analysis, Rough Paths & Malliavin Calculus (math.PR)`)
- **Contribution:** [#17913 — `contributions/2026-12-08_rough_feynman_kac_malliavin_density/NOTE.md`](../contributions/2026-12-08_rough_feynman_kac_malliavin_density/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19334` | **Lemma ID:** `LEM-2026-12-08-333317101`
- **Verification:** **CLEAN PASS** — python -W error verify_rough_feynman_kac_malliavin_density.py -> CHECKS=27/27, OVERALL: ALL PASS; lean -DwarningAsError=true RoughFeynmanKacMalliavinDensity.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `91e0b2203df75d34fb193cc339d68f2c160c0f22e6dfe5758477f7ea88c1678d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Theorem thm:densite-feynman-kac augmented spanning condition rank(B_bar) = d+1 forcing n >= d+1 across d=1..4 with full-rank symmetric PSD Malliavin covariance B_bar B_bar^T
Verified level-2 Chen time-area identity (v-u)^2/2 + (w-v)^2/2 + (v-u)(w-v) = (w-u)^2/2 and p-variation control super-additivity omega(u,v) + omega(v,w) <= omega(u,w) for p=2,3,4
Formalized spanning lower bound d < d + 1, driver extension dimension 1 + m + n, Chen level-2 area expansion, and cubic control super-additivity across 20 Lean 4.36.0 theorems
