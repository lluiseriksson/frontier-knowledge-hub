# Density of Genus-Polynomial Zeros for Bouquets and Dipoles (`arXiv:2612.09328`)

- **Cycle:** `#3003` | **Contrib:** `#24148` | **Sweep:** `#26794`
- **Opportunity ID:** `OPP-2026-12-10-26699`
- **Domain:** `Combinatorics & Graph Genus Polynomials (math.CO)`
- **Python Verifier (`-W error`):** [`verify_genus_poly_bouquets.py`](./verify_genus_poly_bouquets.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9c7f43c82ebebca03ebe0510cf1f68cd767d155da7091a7fce36494e3bf770dd`
- **Lean 4.36.0 Module:** [`GenusPolyBouquetsDipoles.lean`](./GenusPolyBouquetsDipoles.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bouquet/dipole genus recurrences F_n and Q_n prop2:1 / prop2:2 and exact inversion duality Q_n(x) = x^n F_n(-1/x^2), signless Stirling rising factorial s(n,k) eq3, and even/odd polynomial decomposition eq5.

- Verified 3 exact-Q suites covering Q_n/F_n inversion duality up to n=8, n=6 Stirling polynomial coefficients, and even/odd Laurent decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including qCleared_at_3, risingInt_at_1_pos, and even_odd_split_deg3 (ALL_ZERO_BAD)
