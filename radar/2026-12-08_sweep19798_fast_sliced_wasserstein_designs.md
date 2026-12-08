# Sweep #19798 — Fast Approximation of Sliced Wasserstein Distances (`arXiv:2612.11511`, Cycle #1791)

- **Date:** 2026-12-08
- **Paper:** *Fast Approximation of Sliced Wasserstein Distances*, `arXiv:2612.11511` (`Numerical Analysis & Spherical Designs (math.NA, stat.CO)`)
- **Contribution:** [#18302 — `contributions/2026-12-08_fast_sliced_wasserstein_designs/NOTE.md`](../contributions/2026-12-08_fast_sliced_wasserstein_designs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19828` | **Verifier SHA-256:** `e2ed34f19f2e2bed799973c6c40a00a7aad8af3f66631216208ee752d0bbee84`
- **Verification:** **CLEAN PASS** — `python -W error verify_fast_sliced_wasserstein_designs.py` -> `CHECKS=11`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FastSlicedWassersteinDesigns.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q(phi) spherical 5-design isotropy of the 6 icosahedral lines in R^3 and pure-integer 2nd/4th moment isotropy of the 28-line E_7 Gosset polytope in S^6 subset R^8
- Formalized 20 Init-only Lean 4.36.0 theorems for Gosset norm-squared 24 and 56-vertex duality, Q(phi) bilinear symmetry, and variance ratio comparisons (ALL_ZERO_BAD)
