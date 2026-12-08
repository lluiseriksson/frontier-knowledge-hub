# Sweep #20627 — Complex Saddles, Gauge Orbits, and Semiclassical Phases in Schwarzian Theory (`arXiv:2612.11331`, Cycle #2175)

- **Date:** 2026-12-08
- **Paper:** *Complex Saddles, Gauge Orbits, and Semiclassical Phases in Schwarzian Theory*, `arXiv:2612.11331` (`Schwarzian Quantum Mechanics & Conformal Gauge Orbits (hep-th, quant-ph)`)
- **Contribution:** [#18841 — `contributions/2026-12-08_schwarzian_derivative_mobius_invariance/NOTE.md`](../contributions/2026-12-08_schwarzian_derivative_mobius_invariance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20657` | **Verifier SHA-256:** `1486ab7d0f6bc09008116a0f439a8d82a6c0fa3fa073be7d6189434422e8dc01`
- **Verification:** **CLEAN PASS** — `python -W error verify_schwarzian_derivative_mobius_invariance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SchwarzianDerivativeMobiusInvariance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SL(2, Q) Mobius maps confirming vanishing Schwarzian derivatives and gauge saddle bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including schwJet_mobius_pole1, schwJet_scale_f, and caNum_eq_sq (ALL_ZERO_BAD)
