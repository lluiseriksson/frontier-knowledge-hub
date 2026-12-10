# Phases Shift, Geometry Persists: Learning Multipath Priors for High-Mobility Channel Recovery (`arXiv:2612.09693`)

- **Cycle:** `#2853` | **Contrib:** `#23243` | **Sweep:** `#25754`
- **Opportunity ID:** `OPP-2026-12-10-25659`
- **Domain:** `Wireless Signal Processing & Geometry, Multipath Channel Recovery (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_multipath_geobayes.py`](./verify_multipath_geobayes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c2c052fc12e9d1f2304dc01543305ec4c32cd8383cdcb3d63eeb1e4e9a823dfa`
- **Lean 4.36.0 Module:** [`MultipathGeoBayesCR.lean`](./MultipathGeoBayesCR.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coherent vs non-coherent multipath identity Q^coh = Q^nc + Q^cro, exact 2-path & 3-path Cauchy-Schwarz ceiling Q^coh <= |P|*Q^nc, and triangle delay tau^{1B} >= tau_LOS.

- Verified 3 exact-Q suites covering 3-path Lagrange gap identity, destructive/constructive cross-power bounds [-Q^nc, (P-1)Q^nc], and delay peaks
- Formalized 20 Init-only Lean 4.36.0 theorems including coh_two_path_lagrange, coh_le_two_nc, and cro_ge_neg_nc_2d (ALL_ZERO_BAD)
