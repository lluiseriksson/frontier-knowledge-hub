# Sweep #19327 — L^1-Analyticity of Divergence-Form Diffusion Semigroups: Four Examples (`arXiv:2612.11616`, Cycle #1765)

- **Date:** 2026-12-08
- **Paper:** *L^1-Analyticity of Divergence-Form Diffusion Semigroups: Four Examples*, `arXiv:2612.11616` (`Partial Differential Equations & Operator Semigroups (math.AP, math.FA)`)
- **Contribution:** [#17936 — `contributions/2026-12-08_l1_analyticity_diffusion_semigroups/NOTE.md`](../contributions/2026-12-08_l1_analyticity_diffusion_semigroups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19357` | **Verifier SHA-256:** `9e4130963712b5078781b11f5cc29c5e652366e51f3f08a8d485d1d5f74c08b8`
- **Verification:** **CLEAN PASS** — `python -W error verify_l1_analyticity_diffusion_semigroups.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true L1AnalyticityDiffusionSemigroups.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified symbolic Euler quasimode eigenvalues s^2 + i*s, support window 1 < 9/8 < 5/4 < 3/2, Stein optimal sector cos^2 = 4(p-1)/p^2, and explicit anisotropic weight
- Formalized 20 Init-only Lean 4.36.0 theorems covering Stein sector identity p^2 - 4(p-1) = (p-2)^2, scaling exponents, and sector nonnegativity (ALL_ZERO_BAD)
