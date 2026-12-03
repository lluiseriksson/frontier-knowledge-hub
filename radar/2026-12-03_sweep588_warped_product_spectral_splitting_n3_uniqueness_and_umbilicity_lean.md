# Sweep #588 — Sharp Warped Product Spectral Splitting: Constructive Lean 4 Exact Unitary Potential Collapse V_eff = (3-n)(ln phi)'', n=3 Uniqueness & Gauss-Codazzi Umbilicity (`arXiv:2612.02254`)

- **Date (UTC):** 2026-12-03T02:44:34Z
- **Original author(s):** Stefano Mannella & Marco Pozzetta ([arXiv:2612.02254](https://arxiv.org/abs/2612.02254))
- **Contribution:** `contributions/2026-12-03_warped-product-spectral-splitting-n3-uniqueness-and-umbilicity-lean` (#572)
- **Verification:** Python `0/0/0` (`70a432dc5de362bb`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Unitary Potential Collapse `V_eff = (3-n)(ln phi)''` & `n=3` Uniqueness (Lean 4 `4/4`, `0 Classical.choice`):** proves why `gamma_n = 4/(n-1)` yields identically zero unitary potential iff `n = 3`, flips sign between `n = 2` and `n >= 4`, plus 3D Gauss-Codazzi umbilicity.
  - **Exact Dimensional Dichotomy Audit (`0/0/0`):** verifies `n = 2..30` critical coefficients, 40 warping profiles, and unique `(3, 2)` zero-potential solution.
