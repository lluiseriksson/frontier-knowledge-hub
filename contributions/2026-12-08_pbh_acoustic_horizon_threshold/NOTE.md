# The Threshold for Primordial Black Hole Formation: Acoustic Response and Shape Parameters (`arXiv:2612.11403`)

- **Cycle:** `#2154` | **Contrib:** `#18820` | **Sweep:** `#20606`
- **Opportunity ID:** `OPP-2026-12-08-20636`
- **Domain:** `Primordial Black Holes & Cosmological Perturbation Theory (astro-ph.CO, gr-qc, hep-ph)`
- **Python Verifier (`-W error`):** [`verify_pbh_acoustic_horizon_threshold.py`](./verify_pbh_acoustic_horizon_threshold.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=eff1beb61541da48343006025501d9a3d3b7763cde3e5516c326653f0628cc75`
- **Lean 4.36.0 Module:** [`lean/PbhAcousticHorizonThreshold.lean`](./lean/PbhAcousticHorizonThreshold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conformal longitudinal metric invariants g_{ii} - g_{00} = 2 and g_{00} + g_{ii} = -4 Psi alongside radiation horizon scaling 3 ell^2 = tau^2.

- Verified 4 exact-Q longitudinal metric perturbation profiles and radiation acoustic horizon scaling identities
- Formalized 20 Init-only Lean 4.36.0 theorems including metric_gap_invariant, metric_trace_sum, and soundHor3Sq_add_two (ALL_ZERO_BAD)
