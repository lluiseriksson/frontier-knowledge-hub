# Sweep #27310 — Bombieri-Vinogradov Type Mean Value Theorem over Piatetski-Shapiro Sequence with Well-Factorable Weights (`arXiv:2612.09096`, Cycle #3074)

- **Date:** 2026-12-10
- **Paper:** *Bombieri-Vinogradov Type Mean Value Theorem over Piatetski-Shapiro Sequence with Well-Factorable Weights*, `arXiv:2612.09096` (`Number Theory (math.NT)`)
- **Contribution:** [#24589 — `contributions/2026-12-10_piatetski_shapiro_bv/NOTE.md`](../contributions/2026-12-10_piatetski_shapiro_bv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27215` | **Verifier SHA-256:** `f403753c577bd115a26c2bd46c4af0ad3933e6c7850d7ecc2c645ede1e650cd7`
- **Verification:** **CLEAN PASS** — `python -W error verify_piatetski_shapiro_bv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PiatetskiShapiroBV.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q analytic number theory suites confirming divisor convolution identities q=1..30, Peneva level-of-distribution bounds, and coprime AP prime counts
- Formalized 20 Init-only Lean 4.36.0 theorems including peneva_exponent_cleared, peneva_threshold_comparison, and well_factorable_product_bound (ALL_ZERO_BAD)
