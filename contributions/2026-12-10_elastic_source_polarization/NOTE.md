# Localization and coupled polarization recovery of radiating elastic point sources (`arXiv:2612.08661`)

- **Cycle:** `#3248` | **Contrib:** `#25503` | **Sweep:** `#28374`
- **Opportunity ID:** `OPP-2026-12-10-28279`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_elastic_source_polarization.py`](./verify_elastic_source_polarization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6528156a34b8d4dfd04ccb6c549f067428b6bb0a0f87f9a514253384f00a4127`
- **Lean 4.36.0 Module:** [`ElasticSourcePolarization.lean`](./ElasticSourcePolarization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Navier sampling bilinear transpose identity I(z, q) = 31 (lemma:sum / Iequalsumsource), positive-definite 4x4 elastic block Sylvester minors (4, 15) and positivity (thm:Aspd), and Helmholtz P/S wave orthogonality with polarization ratio dominance (globaldominates).

- Verified 3 exact-Q inverse-elasticity suites confirming sampling transpose reciprocity I = 31, 4x4 SPD block positivity, and discrete Helmholtz mode orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including sampling_bilinear_transpose, p_s_wave_orthogonal, and symmetric_block_spd_2x2 (ALL_ZERO_BAD)
