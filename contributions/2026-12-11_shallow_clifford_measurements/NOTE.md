# Joint Optimization of Shallow Clifford Measurements for Molecular Energy Estimation (`arXiv:2612.17178`)

- **Cycle:** `#3572` | **Contrib:** `#27687` | **Sweep:** `#30923`
- **Opportunity ID:** `OPP-2026-12-11-30383`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_shallow_clifford_measurements.py`](./verify_shallow_clifford_measurements.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ced8573364f8240f3dcdfb4226ed95787f837c9f64d81fdd4e3c52e5ef6b5d5c`
- **Lean 4.36.0 Module:** [`ShallowCliffordMeasurements.lean`](./ShallowCliffordMeasurements.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shallow-Clifford shot-allocation & spectral variance bounds (prop:cert-spectral, eq:cert-geometry, eq:em-dir-deriv): exact AM-HM term gap (N_P + N_Q)^2 - 4*N_P*N_Q = (N_P - N_Q)^2, negative directional gradient for score > 1, and 55%/64% median shot savings.

- Verified 3 exact-Q quantum-measurement suites confirming v <= sigma_E^2 <= v_c <= sigma^2 variance chain, score descent criterion, and depth-2/3 savings
- Formalized 20 Init-only Lean 4.36.0 theorems including am_hm_covariance_bound, directional_deriv_negative_if_score_gt_one, and variance_hierarchy_chain (ALL_ZERO_BAD)
