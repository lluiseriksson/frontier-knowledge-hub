# Sweep #30955 — Probing Dynamics in a Pseudostreamer and Implications for the Solar Wind Origin in Large-Scale Coronal Structures (`arXiv:2612.17111`, Cycle #3604)

- **Date:** 2026-12-11
- **Paper:** *Probing Dynamics in a Pseudostreamer and Implications for the Solar Wind Origin in Large-Scale Coronal Structures*, `arXiv:2612.17111` (`Solar and Stellar Astrophysics (astro-ph.SR)`)
- **Contribution:** [#27719 — `contributions/2026-12-11_pseudostreamer_solar_wind_dynamics/NOTE.md`](../contributions/2026-12-11_pseudostreamer_solar_wind_dynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30415` | **Verifier SHA-256:** `296b9a33cdc2f827a34a7e15e84a1c70c9c085328f49e22c9abbbe480e321fb5`
- **Verification:** **CLEAN PASS** — `python -W error verify_pseudostreamer_solar_wind_dynamics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PseudostreamerSolarWindDynamics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q coronal-spectroscopy suites confirming propagating disturbance brackets, bimodal FSI cusp downflow speeds, and FIP ratio inversion
- Formalized 20 Init-only Lean 4.36.0 theorems including cusp_downflow_interval_disjoint, fip_ratio_cleared_exact, and propagating_disturbance_range (ALL_ZERO_BAD)
