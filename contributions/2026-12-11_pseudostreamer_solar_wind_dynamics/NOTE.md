# Probing Dynamics in a Pseudostreamer and Implications for the Solar Wind Origin in Large-Scale Coronal Structures (`arXiv:2612.17111`)

- **Cycle:** `#3604` | **Contrib:** `#27719` | **Sweep:** `#30955`
- **Opportunity ID:** `OPP-2026-12-11-30415`
- **Domain:** `Solar and Stellar Astrophysics (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_pseudostreamer_solar_wind_dynamics.py`](./verify_pseudostreamer_solar_wind_dynamics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=296b9a33cdc2f827a34a7e15e84a1c70c9c085328f49e22c9abbbe480e321fb5`
- **Lean 4.36.0 Module:** [`PseudostreamerSolarWindDynamics.lean`](./PseudostreamerSolarWindDynamics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Solar Orbiter FSI/HRI_EUV/SPICE multi-instrument pseudostreamer diagnostics (eq1): HRI_EUV propagating disturbances 27-250 km/s at period 11.6 +- 2.4 min, strictly separated FSI cusp downflows [66, 88] < [140, 240] km/s, and cleared SPICE FIP bias abundance inversion.

- Verified 3 exact-Q coronal-spectroscopy suites confirming propagating disturbance brackets, bimodal FSI cusp downflow speeds, and FIP ratio inversion
- Formalized 20 Init-only Lean 4.36.0 theorems including cusp_downflow_interval_disjoint, fip_ratio_cleared_exact, and propagating_disturbance_range (ALL_ZERO_BAD)
