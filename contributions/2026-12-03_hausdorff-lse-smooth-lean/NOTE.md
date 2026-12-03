# Euclidean Hausdorff Distance via Log-Sum-Exp Smoothing: Constructive Lean 4 Universal Hausdorff Symmetry, Nonnegativity & Directed-Domination Theorem, Smooth-Max Sandwich Collapse & Zero-Axiom [] Kernel

- **Original Paper:** Blake Cecil, Yunjia Kou, Kevin R. Vixie, [arXiv:2612.02872](https://arxiv.org/abs/2612.02872)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d2946d60c195378`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hausdorff_lse_smooth.py`](src/verify_hausdorff_lse_smooth.py), [`lean/HausdorffLseSmooth.lean`](lean/HausdorffLseSmooth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Blake Cecil, Yunjia Kou, and Kevin R. Vixie ([arXiv:2612.02872](https://arxiv.org/abs/2612.02872), *Computing the Euclidean Hausdorff Distance via Log-Sum-Exp Smoothing*) analyze a two-parameter smooth log-sum-exp relaxation of the Euclidean Hausdorff distance over Euclidean isometries.

## Our Verified Contribution

1. **Universal Hausdorff Symmetry, Nonnegativity & Directed-Domination (`hausdorffMax a b = hausdorffMax b a`, `0, a, b <= hausdorffMax a b`), Smooth-Max Sandwich Collapse & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact symmetric max-metric axioms.
2. **Exact-Q 1D Point-Cloud Hausdorff Audit (`d_H = 1/2`, Python `0/0/0`):** verifies exact rational symmetry and domination.
