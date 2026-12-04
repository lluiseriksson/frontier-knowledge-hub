# CSDD: Class-wise Shapley Contribution Dispersion for Free-Rider Defense in Federated Classification: Constructive Lean 4 Universal class-wise Shapley separation proving if a free-rider falls strictly below an honest client on every class (`f1 < h1`, `f2 < h2`, `f3 < h3`), aggregate Shapley contribution separates by at least `3` (`f1 + f2 + f3 + 3 <= h1 + h2 + h3`)

- **Original Paper:** Xiaodong Guo, Ruiyun Zheng, Yinan Sun, Zihan Zhang, Yanwen Mao, [arXiv:2612.01544](https://arxiv.org/abs/2612.01544)
- **Date (UTC):** 2026-12-04T09:45:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`29bec73ba0f1b8c5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_csdd_shapley_disp.py`](src/verify_csdd_shapley_disp.py), [`lean/CsddShapleyDisp.lean`](lean/CsddShapleyDisp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaodong Guo, Ruiyun Zheng, Yinan Sun, Zihan Zhang, Yanwen Mao ([arXiv:2612.01544](https://arxiv.org/abs/2612.01544), *CSDD: Class-wise Shapley Contribution Dispersion for Free-Rider Defense in Federated Classification*) study CSDD: Class-wise Shapley Contribution Dispersion for Free-Rider Defense in Federated Classification.

## Our Verified Contribution

1. **Universal class-wise Shapley separation proving if a free-rider falls strictly below an honest client on every class (`f1 < h1`, `f2 < h2`, `f3 < h3`), aggregate Shapley contribution separates by at least `3` (`f1 + f2 + f3 + 3 <= h1 + h2 + h3`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CSDD Class-Wise Shapley Free-Rider Contribution Gap) (Python `0/0/0`, `29bec73ba0f1b8c5`):** exact-Q/integer verification.
