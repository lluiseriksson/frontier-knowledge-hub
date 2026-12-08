# Sweep #19998 — Capturing many-body electronic correlations in the equations of state of iron at Earth's mantle conditions (`arXiv:2612.11562`, Cycle #1991)

- **Date:** 2026-12-08
- **Paper:** *Capturing many-body electronic correlations in the equations of state of iron at Earth's mantle conditions*, `arXiv:2612.11562` (`Condensed Matter & Planetary Equations of State (cond-mat.mtrl-sci)`)
- **Contribution:** [#18502 — `contributions/2026-12-08_birch_murnaghan_iron_eos/NOTE.md`](../contributions/2026-12-08_birch_murnaghan_iron_eos/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20028` | **Verifier SHA-256:** `3a47bb8bd6f9073574ef9643811eebf48127848868bdcb3cb07e7e1ef9e7af6e`
- **Verification:** **CLEAN PASS** — `python -W error verify_birch_murnaghan_iron_eos.py` -> `CHECKS=28`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BirchMurnaghanIronEos.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 28 exact-Q BM3 finite-strain Helmholtz derivatives, bulk modulus identities, and DFT+gGA linear FLL double-counting slopes
- Formalized 20 Init-only Lean 4.36.0 theorems including bm3_equilibrium_pressure_zero, bm3_pressure_pos_compressed, and doubleCountPot2_half_filling (ALL_ZERO_BAD)
