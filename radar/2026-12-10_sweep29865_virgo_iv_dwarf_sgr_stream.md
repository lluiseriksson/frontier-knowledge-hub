# Sweep #29865 — Virgo IV: A Diffuse Dwarf Galaxy Hidden in the Sagittarius Stream (`arXiv:2612.15439`, Cycle #3404)

- **Date:** 2026-12-10
- **Paper:** *Virgo IV: A Diffuse Dwarf Galaxy Hidden in the Sagittarius Stream*, `arXiv:2612.15439` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#26774 — `contributions/2026-12-10_virgo_iv_dwarf_sgr_stream/NOTE.md`](../contributions/2026-12-10_virgo_iv_dwarf_sgr_stream/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29770` | **Verifier SHA-256:** `07c3ca50bea5520c951bdce343f419f4c3ea8c04b38c1d002cb2b65fefe39291`
- **Verification:** **CLEAN PASS** — `python -W error verify_virgo_iv_dwarf_sgr_stream.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VirgoIvDwarfSgrStream.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Virgo IV dwarf-galaxy suites confirming Plummer radial decay, 0 < p_mem < 1 posterior bounds, 97 km/s Sgr stream separation, and Jacobi r_J^3 scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including plummer_fraction_strict_inc, wolf_mass_scaling_monotone, and jacobi_denominator_pos (ALL_ZERO_BAD)
