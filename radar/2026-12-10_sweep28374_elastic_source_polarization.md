# Sweep #28374 — Localization and coupled polarization recovery of radiating elastic point sources (`arXiv:2612.08661`, Cycle #3248)

- **Date:** 2026-12-10
- **Paper:** *Localization and coupled polarization recovery of radiating elastic point sources*, `arXiv:2612.08661` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#25503 — `contributions/2026-12-10_elastic_source_polarization/NOTE.md`](../contributions/2026-12-10_elastic_source_polarization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28279` | **Verifier SHA-256:** `6528156a34b8d4dfd04ccb6c549f067428b6bb0a0f87f9a514253384f00a4127`
- **Verification:** **CLEAN PASS** — `python -W error verify_elastic_source_polarization.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ElasticSourcePolarization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q inverse-elasticity suites confirming sampling transpose reciprocity I = 31, 4x4 SPD block positivity, and discrete Helmholtz mode orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including sampling_bilinear_transpose, p_s_wave_orthogonal, and symmetric_block_spd_2x2 (ALL_ZERO_BAD)
