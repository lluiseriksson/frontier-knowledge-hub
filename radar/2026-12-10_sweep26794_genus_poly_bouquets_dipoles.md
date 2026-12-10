# Sweep #26794 — Density of Genus-Polynomial Zeros for Bouquets and Dipoles (`arXiv:2612.09328`, Cycle #3003)

- **Date:** 2026-12-10
- **Paper:** *Density of Genus-Polynomial Zeros for Bouquets and Dipoles*, `arXiv:2612.09328` (`Combinatorics & Graph Genus Polynomials (math.CO)`)
- **Contribution:** [#24148 — `contributions/2026-12-10_genus_poly_bouquets_dipoles/NOTE.md`](../contributions/2026-12-10_genus_poly_bouquets_dipoles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26699` | **Verifier SHA-256:** `9c7f43c82ebebca03ebe0510cf1f68cd767d155da7091a7fce36494e3bf770dd`
- **Verification:** **CLEAN PASS** — `python -W error verify_genus_poly_bouquets.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GenusPolyBouquetsDipoles.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Q_n/F_n inversion duality up to n=8, n=6 Stirling polynomial coefficients, and even/odd Laurent decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including qCleared_at_3, risingInt_at_1_pos, and even_odd_split_deg3 (ALL_ZERO_BAD)
