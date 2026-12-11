# Sweep #30923 — Joint Optimization of Shallow Clifford Measurements for Molecular Energy Estimation (`arXiv:2612.17178`, Cycle #3572)

- **Date:** 2026-12-11
- **Paper:** *Joint Optimization of Shallow Clifford Measurements for Molecular Energy Estimation*, `arXiv:2612.17178` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27687 — `contributions/2026-12-11_shallow_clifford_measurements/NOTE.md`](../contributions/2026-12-11_shallow_clifford_measurements/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30383` | **Verifier SHA-256:** `ced8573364f8240f3dcdfb4226ed95787f837c9f64d81fdd4e3c52e5ef6b5d5c`
- **Verification:** **CLEAN PASS** — `python -W error verify_shallow_clifford_measurements.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShallowCliffordMeasurements.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-measurement suites confirming v <= sigma_E^2 <= v_c <= sigma^2 variance chain, score descent criterion, and depth-2/3 savings
- Formalized 20 Init-only Lean 4.36.0 theorems including am_hm_covariance_bound, directional_deriv_negative_if_score_gt_one, and variance_hierarchy_chain (ALL_ZERO_BAD)
