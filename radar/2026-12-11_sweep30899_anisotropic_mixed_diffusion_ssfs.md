# Sweep #30899 — Self-similar solutions and asymptotic behaviour for anisotropic diffusion in the mixed regime (`arXiv:2612.17226`, Cycle #3548)

- **Date:** 2026-12-11
- **Paper:** *Self-similar solutions and asymptotic behaviour for anisotropic diffusion in the mixed regime*, `arXiv:2612.17226` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#27663 — `contributions/2026-12-11_anisotropic_mixed_diffusion_ssfs/NOTE.md`](../contributions/2026-12-11_anisotropic_mixed_diffusion_ssfs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30359` | **Verifier SHA-256:** `8fda8b9949be482cf62bf00432e3c7889eb3116a58a6ad17fa8b99045effbaab`
- **Verification:** **CLEAN PASS** — `python -W error verify_anisotropic_mixed_diffusion_ssfs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AnisotropicMixedDiffusionSsfs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q mixed-diffusion PDE suites confirming L^1 mass conservation across 3D fast/linear/slow exponents (2/3, 1, 4/3) & asymmetric triples
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_sum_conservation_three, h2_critical_mass_denom_pos, and h3_implies_sigma_pos (ALL_ZERO_BAD)
