# Fast Approximation of Sliced Wasserstein Distances (`arXiv:2612.11511`)

- **Cycle:** `#1791` | **Contrib:** `#18302` | **Sweep:** `#19798`
- **Opportunity ID:** `OPP-2026-12-08-19828`
- **Domain:** `Numerical Analysis & Spherical Designs (math.NA, stat.CO)`
- **Python Verifier (`-W error`):** [`verify_fast_sliced_wasserstein_designs.py`](./verify_fast_sliced_wasserstein_designs.py) — `CHECKS=11`, `OVERALL: ALL PASS`, `CERT_SHA256=e2ed34f19f2e2bed799973c6c40a00a7aad8af3f66631216208ee752d0bbee84`
- **Lean 4.36.0 Module:** [`lean/FastSlicedWassersteinDesigns.lean`](./lean/FastSlicedWassersteinDesigns.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs deterministic spherical 5-design Sliced Wasserstein estimators via 6 icosahedral lines in R^3 (V <= 8 UnifOrtho) and 28 Gosset E_7 lines in S^6 (V <= 1.3 UnifOrtho).

- Verified exact Q(phi) spherical 5-design isotropy of the 6 icosahedral lines in R^3 and pure-integer 2nd/4th moment isotropy of the 28-line E_7 Gosset polytope in S^6 subset R^8
- Formalized 20 Init-only Lean 4.36.0 theorems for Gosset norm-squared 24 and 56-vertex duality, Q(phi) bilinear symmetry, and variance ratio comparisons (ALL_ZERO_BAD)
