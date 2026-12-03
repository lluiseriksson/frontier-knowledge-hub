# Interior regularity for the sigma_k-Loewner-Nirenberg problem on convex domains: Constructive Lean 4 Universal 3D PD-Hessian Elementary-Symmetric Positivity (sigma_1, sigma_2, sigma_3 > 0) & Parameter Range

- **Original Paper:** Wangzhe Wu, [arXiv:2612.03766](https://arxiv.org/abs/2612.03766)
- **Date (UTC):** 2026-12-03T17:03:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e28b25a1ee8b6821`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_sigma_k_loewner.py`](src/verify_sigma_k_loewner.py), [`lean/SigmaKLoewner.lean`](lean/SigmaKLoewner.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wangzhe Wu ([arXiv:2612.03766](https://arxiv.org/abs/2612.03766), *Interior regularity for the sigma_k-Loewner-Nirenberg problem on convex domains*) solve the Li-Nguyen problem by proving interior smoothness and strict PD Euclidean Hessian of -u^{-2/(n-2)} for 2 <= k <= n, n >= 3.

## Our Verified Contribution

1. **Universal 3D PD-Hessian Elementary-Symmetric Positivity (sigma_1, sigma_2, sigma_3 > 0) & Parameter Range (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Elementary Symmetric Polynomials & Maclaurin Audit (Python `0/0/0`, `e28b25a1ee8b6821`):** exact-Q/integer verification.
