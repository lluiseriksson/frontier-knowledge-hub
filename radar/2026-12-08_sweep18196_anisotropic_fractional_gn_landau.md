# Sweep #18196 — Anisotropic Fractional GN & Landau Inequalities (`arXiv:2612.06324`, Cycle #1524)

- **Date:** 2026-12-08
- **Paper:** *Fractional Gagliardo-Nirenberg and Landau Inequalities in Anisotropic Mixed Sobolev Spaces*, `arXiv:2612.06324` (`Harmonic Analysis / Anisotropic Mixed Sobolev Inequalities (math.AP, math.FA)`)
- **Contribution:** [#17024 — `contributions/2026-12-08_anisotropic_fractional_gn_landau/NOTE.md`](../contributions/2026-12-08_anisotropic_fractional_gn_landau/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18226` | **Lemma ID:** `LEM-2026-12-08-333316883`
- **Verification:** **CLEAN PASS** — python -W error verify_anisotropic_fractional_gn_landau.py -> CHECKS=4110/4110, OVERALL: ALL PASS; lean -DwarningAsError=true AnisotropicFractionalGnLandau.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `db70c0ecc9f9e46d708eaf7d6f6de173215bf5613c7689b74193e9c051ccf087`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Corrected anisotropic homogeneity identity 1/q = a_i*m/D_a + (1-theta)/r + theta*(1/p - nu/D_a) with D_a = sum alpha_j
Exact Littlewood-Paley/Bernstein scaling cancellation a_i*m + D_a*[(1-theta)(1/r-1/q) + theta(1/p-1/q)] = theta*nu and isotropic limit D_a = k
Exact first-order L^infty Landau exponent theta = alpha_i / (nu - D_a/p) <= 1 throughout subcritical regime nu*p > D_a
