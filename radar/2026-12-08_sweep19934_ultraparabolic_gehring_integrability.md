# Sweep #19934 — Higher gradient integrability for nonlinear ultraparabolic equations (`arXiv:2612.11010`, Cycle #1927)

- **Date:** 2026-12-08
- **Paper:** *Higher gradient integrability for nonlinear ultraparabolic equations*, `arXiv:2612.11010` (`Kinetic & Ultraparabolic PDEs (math.AP)`)
- **Contribution:** [#18438 — `contributions/2026-12-08_ultraparabolic_gehring_integrability/NOTE.md`](../contributions/2026-12-08_ultraparabolic_gehring_integrability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19964` | **Verifier SHA-256:** `14e99e1054913d2d70823388f8d863072fe53e5d3e04abe12e03cd4bd901a64e`
- **Verification:** **CLEAN PASS** — `python -W error verify_ultraparabolic_gehring_integrability.py` -> `CHECKS=98`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UltraparabolicGehringIntegrability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 98 exact-Q monotone exponent bounds p = (2Q+4)/(Q+4) in (1, 2) and Caccioppoli energy coefficients
- Formalized 20 Init-only Lean 4.36.0 theorems proving strict dimension monotonicity kinExp_strictly_increasing, Vitali factor 5 dilation, and Delta > 2 c^2 gaps (ALL_ZERO_BAD)
