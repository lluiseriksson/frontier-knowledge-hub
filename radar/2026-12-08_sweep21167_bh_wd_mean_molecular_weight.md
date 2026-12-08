# Sweep #21167 — A path to a wide black hole-white dwarf binary: a 25 M_sun progenitor for the white dwarf (`arXiv:2612.11142`, Cycle #2270)

- **Date:** 2026-12-08
- **Paper:** *A path to a wide black hole-white dwarf binary: a 25 M_sun progenitor for the white dwarf*, `arXiv:2612.11142` (`Stellar Astrophysics & Black Hole-White Dwarf Progenitors (astro-ph.SR)`)
- **Contribution:** [#19206 — `contributions/2026-12-08_bh_wd_mean_molecular_weight/NOTE.md`](../contributions/2026-12-08_bh_wd_mean_molecular_weight/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21197` | **Verifier SHA-256:** `5f9a8396f2a2638c6a7425613cab14903fb93e68e232286792db08c445f6ae71`
- **Verification:** **CLEAN PASS** — `python -W error verify_bh_wd_mean_molecular_weight.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BhWdMeanMolecularWeight.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stellar composition regimes confirming inverse mean molecular weight mass conservation and bounds mu in [1/2, 2]
- Formalized 20 Init-only Lean 4.36.0 theorems including invMuRaw_eq_elim, invMuRaw_bounds, and rocheRate_add_decomp (ALL_ZERO_BAD)
