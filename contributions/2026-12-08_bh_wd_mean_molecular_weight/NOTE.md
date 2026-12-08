# A path to a wide black hole-white dwarf binary: a 25 M_sun progenitor for the white dwarf (`arXiv:2612.11142`)

- **Cycle:** `#2270` | **Contrib:** `#19206` | **Sweep:** `#21167`
- **Opportunity ID:** `OPP-2026-12-08-21197`
- **Domain:** `Stellar Astrophysics & Black Hole-White Dwarf Progenitors (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_bh_wd_mean_molecular_weight.py`](./verify_bh_wd_mean_molecular_weight.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5f9a8396f2a2638c6a7425613cab14903fb93e68e232286792db08c445f6ae71`
- **Lean 4.36.0 Module:** [`lean/BhWdMeanMolecularWeight.lean`](./lean/BhWdMeanMolecularWeight.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies fully-ionized stellar EOS inverse mean molecular weight 1/mu = 2X + (3/4)Y + (1/2)Z = 2 - (5/4)Y - (3/2)Z and Roche mass-transfer rate exponents.

- Verified 3 exact-Q stellar composition regimes confirming inverse mean molecular weight mass conservation and bounds mu in [1/2, 2]
- Formalized 20 Init-only Lean 4.36.0 theorems including invMuRaw_eq_elim, invMuRaw_bounds, and rocheRate_add_decomp (ALL_ZERO_BAD)
