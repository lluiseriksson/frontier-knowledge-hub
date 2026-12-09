# Sweep #23686 — The coldest neutron star bounds the flux of grand-unified magnetic monopoles (`arXiv:2612.10460`, Cycle #2565)

- **Date:** 2026-12-09
- **Paper:** *The coldest neutron star bounds the flux of grand-unified magnetic monopoles*, `arXiv:2612.10460` (`Nuclear Astrophysics, Neutron Star Thermodynamics & Magnetic Monopole Bounds (nucl-th, gr-qc)`)
- **Contribution:** [#21455 — `contributions/2026-12-09_neutron_star_monopole_flux/NOTE.md`](../contributions/2026-12-09_neutron_star_monopole_flux/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23591` | **Verifier SHA-256:** `398d236d5080771c2db5fcd38b9844dca921d622a5a98d8a7a500234665b04b8`
- **Verification:** **CLEAN PASS** — `python -W error verify_neutron_star_monopole_flux.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeutronStarMonopoleFlux.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Schwarzschild capture b_max^2, Tolman chemical potential redshift, and discrete first-law energy checks
- Formalized 20 Init-only Lean 4.36.0 theorems including horizon_outside_pos, compact_star_lt_radius, and luminosity_nonneg (ALL_ZERO_BAD)
