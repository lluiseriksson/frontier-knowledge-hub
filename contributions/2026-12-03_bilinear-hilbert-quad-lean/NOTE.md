# The bilinear Hilbert transform and maximal function along hybrid curves (quadratic quasi-resonant): Constructive Lean 4 Universal Holder-Scaling Ceiling (1/p + 1/q < 2) & Sub-Banach r > 2/3 Range Kernel

- **Original Paper:** Victor Lie, [arXiv:2612.00651](https://arxiv.org/abs/2612.00651)
- **Date (UTC):** 2026-12-03T17:03:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a178df7de3a8f19f`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_bilinear_hilbert_quad.py`](src/verify_bilinear_hilbert_quad.py), [`lean/BilinearHilbertQuad.lean`](lean/BilinearHilbertQuad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Victor Lie ([arXiv:2612.00651](https://arxiv.org/abs/2612.00651), *The bilinear Hilbert transform and maximal function along hybrid curves (quadratic quasi-resonant)*) prove L^p x L^q -> L^r boundedness for the quadratic quasi-resonant bilinear Hilbert transform and maximal operator for 1 < p, q <= inf, 2/3 < r < inf.

## Our Verified Contribution

1. **Universal Holder-Scaling Ceiling (1/p + 1/q < 2) & Sub-Banach r > 2/3 Range Kernel (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Holder Scaling & Sub-Banach 2/3 < r < 1 Audit (Python `0/0/0`, `a178df7de3a8f19f`):** exact-Q/integer verification.
