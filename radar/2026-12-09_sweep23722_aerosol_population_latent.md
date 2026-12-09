# Sweep #23722 — Generating Particle-Resolved Aerosol Populations from Linear Latent Embeddings and Partial Observations (`arXiv:2612.10370`, Cycle #2601)

- **Date:** 2026-12-09
- **Paper:** *Generating Particle-Resolved Aerosol Populations from Linear Latent Embeddings and Partial Observations*, `arXiv:2612.10370` (`Atmospheric Physics & Machine Learning (physics.ao-ph, cs.LG)`)
- **Contribution:** [#21491 — `contributions/2026-12-09_aerosol_population_latent/NOTE.md`](../contributions/2026-12-09_aerosol_population_latent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23627` | **Verifier SHA-256:** `d9fe75e7e601acfbdfc3564355acd3172895b5dd4d626b9550e44893cbc8a0f4`
- **Verification:** **CLEAN PASS** — `python -W error verify_aerosol_population_latent.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AerosolPopulationLatent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q distribution bridge normalization, linear mixing latent envelope (z_N=46/7, z_M=10), and E[m] / E[1/m] reciprocity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mix_lower_bound, mix_upper_bound, and observable_expectation_additive (ALL_ZERO_BAD)
