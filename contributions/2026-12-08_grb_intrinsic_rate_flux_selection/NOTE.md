# Intrinsic Rates of Gamma-Ray Bursts (`arXiv:2612.11665`)

- **Cycle:** `#2091` | **Contrib:** `#18757` | **Sweep:** `#20543`
- **Opportunity ID:** `OPP-2026-12-08-20573`
- **Domain:** `Gamma-Ray Burst Cosmological Selection & Flux Limits (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_grb_intrinsic_rate_flux_selection.py`](./verify_grb_intrinsic_rate_flux_selection.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=808d2ec4c0f93eb1f0fffee3582a0b33b284700901292045ee235a71a8145c02`
- **Lean 4.36.0 Module:** [`lean/GrbIntrinsicRateFluxSelection.lean`](./lean/GrbIntrinsicRateFluxSelection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Heaviside flux selection step Theta[L*kappa - P_lim], luminosity-distance attenuation factor kappa ~ 1/(4*pi*d_L^2*k), and (1+z) rate dilation.

- Verified 8 exact-Q distance-dependent GRB threshold curves and redshift time-dilation density rates
- Formalized 20 Init-only Lean 4.36.0 theorems including detStep_mono_lum, detStep_anti_plim, and dilDen_double_dl (ALL_ZERO_BAD)
