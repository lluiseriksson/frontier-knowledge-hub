# Hyperboloidal evolution of binary black hole systems (`arXiv:2612.09955`)

- **Cycle:** `#2758` | **Contrib:** `#22778` | **Sweep:** `#25214`
- **Opportunity ID:** `OPP-2026-12-09-25119`
- **Domain:** `General Relativity & Numerical Relativity, Hyperboloidal BBH Compactification (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_hyperboloidal_bbh.py`](./verify_hyperboloidal_bbh.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=99bd83542c0d5defbc4151223bf702d4ec9dd5fea8c692dfe8fa891fc58e51be`
- **Lean 4.36.0 Module:** [`lean/HyperboloidalBBHCompactification.lean`](./lean/HyperboloidalBBHCompactification.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact C^6 transition polynomial B(7,7)=1/12012 reflection symmetry & vanishing boundary derivatives (k=1..6) plus scri+ null characteristic cancellation.

- Verified 3 exact-Q suites over the 13th-degree C^6 hyperboloidal weight (B(7,7)^-1 = 12012), scri+ null gauge cancellation, and Z4c tracelessness
- Formalized 20 Init-only Lean 4.36.0 theorems including betaIntegrand_symm, scriNullChar_zero_when_matched, and scriNullChar_scale_abar (ALL_ZERO_BAD)
