# How Pressure Bump Morphology Dictates Planet Formation Efficiency in Protoplanetary Disks (`arXiv:2612.17332`)

- **Cycle:** `#3460` | **Contrib:** `#27215` | **Sweep:** `#30366`
- **Opportunity ID:** `OPP-2026-12-11-30271`
- **Domain:** `Earth and Planetary Astrophysics (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_protoplanetary_pressure_bump_planet.py`](./verify_protoplanetary_pressure_bump_planet.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f7189cbacffb25d1d620a2e1eddc6a1efc82be67c56ea8a8d08b277ecc2fc931`
- **Lean 4.36.0 Module:** [`ProtoplanetaryPressureBumpPlanet.lean`](./ProtoplanetaryPressureBumpPlanet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaussian pressure-bump gradient slope dlnP/dlnr = -11/4 - r0/Rc = -59/20 at r = r0 = 10 au & dust-trap eta sign reversal (eq:dlnP_dlnr), Stokes fragmentation quadratic velocity scaling & (Hd/Hg)^2 = alpha/(alpha + St) confinement (eq:Stfrag/eq:Hd), and 7x7 grid + 7.7% vs 32.7% second-gen rates.

- Verified 3 exact-Q protoplanetary-disk suites confirming gap-center pressure slope, dust confinement fraction, and 7x7 (A, w) formation rate contrasts
- Formalized 20 Init-only Lean 4.36.0 theorems including gap_center_gradient_vanishes, dust_scale_height_ratio_lt_one, and stfrag_velocity_square_scaling (ALL_ZERO_BAD)
