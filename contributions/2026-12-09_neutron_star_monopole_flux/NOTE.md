# The coldest neutron star bounds the flux of grand-unified magnetic monopoles (`arXiv:2612.10460`)

- **Cycle:** `#2565` | **Contrib:** `#21455` | **Sweep:** `#23686`
- **Opportunity ID:** `OPP-2026-12-09-23591`
- **Domain:** `Nuclear Astrophysics, Neutron Star Thermodynamics & Magnetic Monopole Bounds (nucl-th, gr-qc)`
- **Python Verifier (`-W error`):** [`verify_neutron_star_monopole_flux.py`](./verify_neutron_star_monopole_flux.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=398d236d5080771c2db5fcd38b9844dca921d622a5a98d8a7a500234665b04b8`
- **Lean 4.36.0 Module:** [`lean/NeutronStarMonopoleFlux.lean`](./lean/NeutronStarMonopoleFlux.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Schwarzschild capture impact parameter b_max^2(w), Tolman-Ehrenfest redshift factor 1-2M/R, and discrete first-law trapezoidal integration.

- Verified 3 exact-Q Schwarzschild capture b_max^2, Tolman chemical potential redshift, and discrete first-law energy checks
- Formalized 20 Init-only Lean 4.36.0 theorems including horizon_outside_pos, compact_star_lt_radius, and luminosity_nonneg (ALL_ZERO_BAD)
