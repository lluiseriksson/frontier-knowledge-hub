# Complex Saddles, Gauge Orbits, and Semiclassical Phases in Schwarzian Theory (`arXiv:2612.11331`)

- **Cycle:** `#2175` | **Contrib:** `#18841` | **Sweep:** `#20627`
- **Opportunity ID:** `OPP-2026-12-08-20657`
- **Domain:** `Schwarzian Quantum Mechanics & Conformal Gauge Orbits (hep-th, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_schwarzian_derivative_mobius_invariance.py`](./verify_schwarzian_derivative_mobius_invariance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1486ab7d0f6bc09008116a0f439a8d82a6c0fa3fa073be7d6189434422e8dc01`
- **Lean 4.36.0 Module:** [`lean/SchwarzianDerivativeMobiusInvariance.lean`](./lean/SchwarzianDerivativeMobiusInvariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Mobius annihilation Sch(F, u) = 0, quadratic scale covariance of the Schwarzian jet, and saddle AM-GM bound c_a >= 1.

- Verified 3 exact-Q SL(2, Q) Mobius maps confirming vanishing Schwarzian derivatives and gauge saddle bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including schwJet_mobius_pole1, schwJet_scale_f, and caNum_eq_sq (ALL_ZERO_BAD)
