# TanField: Local Geometric Reference Fields for Training-Free 3D Anomaly Detection (`arXiv:2612.10699`)

- **Cycle:** `#2472` | **Contrib:** `#20977` | **Sweep:** `#23148`
- **Opportunity ID:** `OPP-2026-12-09-22674`
- **Domain:** `Geometric 3D Anomaly Fields & Quantile Floor Envelopes (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_tanfield_envelope_energy.py`](./verify_tanfield_envelope_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=daaec186133aceed34df7682f748f2bea7f5432b84081779fb8189fd657b9a6d`
- **Lean 4.36.0 Module:** [`lean/TanfieldEnvelopeEnergy.lean`](./lean/TanfieldEnvelopeEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tangent geometric anomaly energy E^2 = d~^2 + w~^2 + (w_int theta~)^2 >= 0, envelope minimum monotonicity, and quantile floor bounds.

- Verified 3 exact-Q tangent energy decomposition, sigma_theta >= 0.08 quantile floor, and local centroid radius checks
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_sq_nonneg, env_min_monotone, and sigma_ge_floor (ALL_ZERO_BAD)
