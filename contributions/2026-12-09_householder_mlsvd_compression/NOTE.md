# Efficient tensor compression and optimization for the canonical polyadic decomposition (`arXiv:2612.10769`)

- **Cycle:** `#2433` | **Contrib:** `#20559` | **Sweep:** `#22665`
- **Opportunity ID:** `OPP-2026-12-09-22255`
- **Domain:** `Householder Reflectors & MLSVD Tensor Compression (cs.MS)`
- **Python Verifier (`-W error`):** [`verify_householder_mlsvd_compression.py`](./verify_householder_mlsvd_compression.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cf025ac93ecdaf49c4c8cfc025c412ddd6de97bd464d259935a11cca3a5cf595`
- **Lean 4.36.0 Module:** [`lean/HouseholderMlsvdCompression.lean`](./lean/HouseholderMlsvdCompression.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cleared-denominator Householder symmetry, involution H^2 = ||v||^4 I, norm isometry, and SVD component clamping [1, I_l].

- Verified 3 exact-Q Householder involution/isometry/symmetry, SVD component clamping, and Gram PSD quadratic checks
- Formalized 20 Init-only Lean 4.36.0 theorems including hh_symmetric, hh_involution_1, and hh_isometry_norm_sq (ALL_ZERO_BAD)
