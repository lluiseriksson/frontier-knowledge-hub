# Local learnable coarsening of unstructured grids: Constructive Lean 4 Universal Mesh-Coarsening Reduction proving coarsening a fine unstructured mesh of `fine` nodes to `1 <= coarse` (`coarse < fine`) coarse nodes removes `fine - coarse` nodes satisfying `1 <= fine - coarse`, `fine - coarse < fine`, and `(fine - coarse) + coarse = fine`.

- **Original Paper:** Alexander Ryabov, Viacheslav Naumov, Sergei Shumilin et al., [arXiv:2611.41646](https://arxiv.org/abs/2611.41646)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2fa44c1af4bfd123`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unstr_grid_crs.py`](src/verify_unstr_grid_crs.py), [`lean/UnstrGridCrs.lean`](lean/UnstrGridCrs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Ryabov, Viacheslav Naumov, Sergei Shumilin et al. ([arXiv:2611.41646](https://arxiv.org/abs/2611.41646), *Local learnable coarsening of unstructured grids*) study Local learnable coarsening of unstructured grids.

## Our Verified Contribution

1. **Universal Mesh-Coarsening Reduction proving coarsening a fine unstructured mesh of `fine` nodes to `1 <= coarse` (`coarse < fine`) coarse nodes removes `fine - coarse` nodes satisfying `1 <= fine - coarse`, `fine - coarse < fine`, and `(fine - coarse) + coarse = fine`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Learnable Unstructured-Grid Coarsening Node-Reduction Conservation) (Python `0/0/0`, `2fa44c1af4bfd123`):** exact-Q/integer verification.
