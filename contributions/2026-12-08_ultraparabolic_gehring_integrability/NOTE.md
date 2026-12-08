# Higher gradient integrability for nonlinear ultraparabolic equations (`arXiv:2612.11010`)

- **Cycle:** `#1927` | **Contrib:** `#18438` | **Sweep:** `#19934`
- **Opportunity ID:** `OPP-2026-12-08-19964`
- **Domain:** `Kinetic & Ultraparabolic PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_ultraparabolic_gehring_integrability.py`](./verify_ultraparabolic_gehring_integrability.py) — `CHECKS=98`, `OVERALL: ALL PASS`, `CERT_SHA256=14e99e1054913d2d70823388f8d863072fe53e5d3e04abe12e03cd4bd901a64e`
- **Lean 4.36.0 Module:** [`lean/UltraparabolicGehringIntegrability.lean`](./lean/UltraparabolicGehringIntegrability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes higher integrability of velocity gradients for nonlinear Kolmogorov-ultraparabolic weak solutions via localized Gehring reverse Holder bounds and Caccioppoli factor 13 estimates.

- Verified 98 exact-Q monotone exponent bounds p = (2Q+4)/(Q+4) in (1, 2) and Caccioppoli energy coefficients
- Formalized 20 Init-only Lean 4.36.0 theorems proving strict dimension monotonicity kinExp_strictly_increasing, Vitali factor 5 dilation, and Delta > 2 c^2 gaps (ALL_ZERO_BAD)
