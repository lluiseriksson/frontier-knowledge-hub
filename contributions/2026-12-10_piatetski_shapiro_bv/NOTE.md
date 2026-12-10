# Bombieri-Vinogradov Type Mean Value Theorem over Piatetski-Shapiro Sequence with Well-Factorable Weights (`arXiv:2612.09096`)

- **Cycle:** `#3074` | **Contrib:** `#24589` | **Sweep:** `#27310`
- **Opportunity ID:** `OPP-2026-12-10-27215`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_piatetski_shapiro_bv.py`](./verify_piatetski_shapiro_bv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f403753c577bd115a26c2bd46c4af0ad3933e6c7850d7ecc2c645ede1e650cd7`
- **Lean 4.36.0 Module:** [`PiatetskiShapiroBV.lean`](./PiatetskiShapiroBV.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies well-factorable divisor convolution tau_kappa * tau_kappa = tau_{2*kappa} eq:ps-weight-definition, Peneva exponent xi = 5*gamma/4 - 13/12 threshold 608/675 > 13/15, and prime AP discrepancy sum up to x=100.

- Verified 3 exact-Q analytic number theory suites confirming divisor convolution identities q=1..30, Peneva level-of-distribution bounds, and coprime AP prime counts
- Formalized 20 Init-only Lean 4.36.0 theorems including peneva_exponent_cleared, peneva_threshold_comparison, and well_factorable_product_bound (ALL_ZERO_BAD)
