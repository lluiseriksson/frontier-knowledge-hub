# Wide ultracool companions to white dwarfs in Euclid DR1 (`arXiv:2612.17138`)

- **Cycle:** `#3590` | **Contrib:** `#27705` | **Sweep:** `#30941`
- **Opportunity ID:** `OPP-2026-12-11-30401`
- **Domain:** `Solar and Stellar Astrophysics (astro-ph.SR); Earth and Planetary Astrophysics (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_euclid_white_dwarf_companions.py`](./verify_euclid_white_dwarf_companions.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=521ac296a8f1003c4d93b38ed90ecf5fb94022a01a812121c6a3baba7f387ac5`
- **Lean 4.36.0 Module:** [`EuclidWhiteDwarfCompanions.lean`](./EuclidWhiteDwarfCompanions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Euclid DR1 resolved white-dwarf ultracool companion associations & Bayesian odds scaling: 9 associated pairs (6 new + 2 benchmarks + 1 M6), 12 spectroscopic + 34 photometric systems, clipped 3000 au search cones, and P_bound = O/(1 + O) monotonicity.

- Verified 3 exact-Q exoplanet/WD-benchmark suites confirming 9-system association census, 5-mag factor-10 distance modulus scaling, and Bayesian odds monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including associated_companions_taxonomy_sum, bayesian_odds_monotone_cleared, and spectroscopic_plus_photometric_46 (ALL_ZERO_BAD)
