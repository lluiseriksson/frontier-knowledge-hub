# Generating a synthetic population of gamma-ray pulsar wind nebulae and halos (`arXiv:2612.11600`)

- **Cycle:** `#2069` | **Contrib:** `#18580` | **Sweep:** `#20076`
- **Opportunity ID:** `OPP-2026-12-08-20106`
- **Domain:** `Pulsar Wind Nebula Astrophysics & Dipole Spindown (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_pulsar_wind_nebula_spindown_power.py`](./verify_pulsar_wind_nebula_spindown_power.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=251c84804fcee09e6924572c8e5f579e695f815ef444f3805eead26195e74f2a`
- **Lean 4.36.0 Module:** [`lean/PulsarWindNebulaSpindownPower.lean`](./lean/PulsarWindNebulaSpindownPower.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dipole spindown K B^2 Omega^3 octic doubling law, magnetic decay bounds B(t) in [B_min, B_0], and PWN expansion exponents 6/5 > 1 > 3/10.

- Verified 8 exact-Q decaying-field dipole spindown curves and three-phase radius exponent ordering 12/10 > 10/10 > 3/10
- Formalized 20 Init-only Lean 4.36.0 theorems including spindownMag_double_spin, bfieldMixNum_le_max, and exp_order_0_1 (ALL_ZERO_BAD)
