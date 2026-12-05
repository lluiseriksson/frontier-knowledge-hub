# Sweep #6666 — Local learnable coarsening of unstructured grids: Constructive Lean 4 Universal Mesh-Coarsening Reduction proving coarsening a fine unstructured mesh of `fine` nodes to `1 <= coarse` (`coarse < fine`) coarse nodes removes `fine - coarse` nodes satisfying `1 <= fine - coarse`, `fine - coarse < fine`, and `(fine - coarse) + coarse = fine`. (`arXiv:2611.41646`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Alexander Ryabov, Viacheslav Naumov, Sergei Shumilin et al. ([arXiv:2611.41646](https://arxiv.org/abs/2611.41646))
- **Contribution:** `contributions/2026-12-04_unstr-grid-crs-lean` (#6405)
- **Verification:** Python `0/0/0` (`2fa44c1af4bfd123`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Mesh-Coarsening Reduction proving coarsening a fine unstructured mesh of `fine` nodes to `1 <= coarse` (`coarse < fine`) coarse nodes removes `fine - coarse` nodes satisfying `1 <= fine - coarse`, `fine - coarse < fine`, and `(fine - coarse) + coarse = fine`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Learnable Unstructured-Grid Coarsening Node-Reduction Conservation) (`0/0/0`):** exact arithmetic audit (`2fa44c1af4bfd123`).
