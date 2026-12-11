# Sweep #30941 — Wide ultracool companions to white dwarfs in Euclid DR1 (`arXiv:2612.17138`, Cycle #3590)

- **Date:** 2026-12-11
- **Paper:** *Wide ultracool companions to white dwarfs in Euclid DR1*, `arXiv:2612.17138` (`Solar and Stellar Astrophysics (astro-ph.SR); Earth and Planetary Astrophysics (astro-ph.EP)`)
- **Contribution:** [#27705 — `contributions/2026-12-11_euclid_white_dwarf_companions/NOTE.md`](../contributions/2026-12-11_euclid_white_dwarf_companions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30401` | **Verifier SHA-256:** `521ac296a8f1003c4d93b38ed90ecf5fb94022a01a812121c6a3baba7f387ac5`
- **Verification:** **CLEAN PASS** — `python -W error verify_euclid_white_dwarf_companions.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EuclidWhiteDwarfCompanions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exoplanet/WD-benchmark suites confirming 9-system association census, 5-mag factor-10 distance modulus scaling, and Bayesian odds monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including associated_companions_taxonomy_sum, bayesian_odds_monotone_cleared, and spectroscopic_plus_photometric_46 (ALL_ZERO_BAD)
