# Extremal Properties of the Backward Shift Operator on Hardy Spaces (`arXiv:2612.08959`)

- **Cycle:** `#3136` | **Contrib:** `#25026` | **Sweep:** `#27817`
- **Opportunity ID:** `OPP-2026-12-10-27722`
- **Domain:** `Complex Variables / Analysis / Functional Analysis (math.CV; math.CA; math.FA)`
- **Python Verifier (`-W error`):** [`verify_hardy_backward_shift.py`](./verify_hardy_backward_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=acdf125c9fc63ab71c0a19d60374ebeace276177608f7163dd2466fb1bbabe54`
- **Lean 4.36.0 Module:** [`HardyBackwardShift.lean`](./HardyBackwardShift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hardy backward shift norm contraction ||B^k f||_2^2 eqn:HpNorm, discrete least superharmonic majorant obstacle equality lem:SuperharmonicMajorant, and Riesz critical exponent 4/p* eqn:CriticalExponentRiesz.

- Verified 3 exact-Q Hardy-space suites confirming Parseval shift contraction, concave obstacle coincidence vs harmonic strict-gap regions, and Holder conjugate exponent identities
- Formalized 20 Init-only Lean 4.36.0 theorems including holder_conjugate_cleared, discrete_harmonic_above_obstacle, and outer_factor_modulus_sq (ALL_ZERO_BAD)
