# Energy-growth constraints from gamma-ray burst afterglow images: robustness to density and brightness evolution (`arXiv:2612.11485`)

- **Cycle:** `#2120` | **Contrib:** `#18786` | **Sweep:** `#20572`
- **Opportunity ID:** `OPP-2026-12-08-20602`
- **Domain:** `GRB Blast-Wave Energy Injection & Stratification (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_grb_afterglow_energy_growth.py`](./verify_grb_afterglow_energy_growth.py) — `CHECKS=18`, `OVERALL: ALL PASS`, `CERT_SHA256=e3e113a877b232214347d37c4622fb14d3270f7f019ee3fe4a72b20e0787a8ad`
- **Lean 4.36.0 Module:** [`lean/GrbAfterglowEnergyGrowth.lean`](./lean/GrbAfterglowEnergyGrowth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact GRB image energy-growth index coupling e = (4 - k)r - 1 >= 2r - 1 = 4h - 3 and elongation floor A_j >= 2.

- Verified 18 exact-Q stratification sweeps k in [0, 2] confirming e >= 2r - 1 = 4h - 3 and image aspect floors
- Formalized 20 Init-only Lean 4.36.0 theorems including eGrowth_ge_wind, wind_eq_hFloor_cleared, and aspectMax2_mono (ALL_ZERO_BAD)
