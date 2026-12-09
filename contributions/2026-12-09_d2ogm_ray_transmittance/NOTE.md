# D2-OGM: Dual-Domain Occupancy Grid Mapping (`arXiv:2612.10783`)

- **Cycle:** `#2425` | **Contrib:** `#20551` | **Sweep:** `#22657`
- **Opportunity ID:** `OPP-2026-12-09-22247`
- **Domain:** `Dual-Domain Volumetric Ray Occupancy Mapping (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_d2ogm_ray_transmittance.py`](./verify_d2ogm_ray_transmittance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a0239f4429f18ab09c7e837271668ad46e862c3ed980fc1d19b3f8643f08885b`
- **Lean 4.36.0 Module:** [`lean/D2OgmRayTransmittance.lean`](./lean/D2OgmRayTransmittance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact multi-step ray hit/transmittance mass conservation sum(y_hat_k) + x_K = x_0 and ReLU boundary difference bounds.

- Verified 3 exact-Q volumetric ray conservation, Cartesian forward-sensor product identity, and ReLU dual-domain boundary checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ray_three_step_conservation, pass_step_antitone, and relu_diff_le_self (ALL_ZERO_BAD)
