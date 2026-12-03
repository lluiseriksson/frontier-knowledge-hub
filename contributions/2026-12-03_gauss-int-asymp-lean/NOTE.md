# Asymptotic Approximation of a Gaussian Integral: Constructive Lean 4 Universal Superlinear Decay-Exponent Proof (alpha^2 > 2 -> alpha^2 - 1 > 1) & Proportion Complement Window

- **Original Paper:** Claude Petit, Aline Roumy, [arXiv:2612.02553](https://arxiv.org/abs/2612.02553)
- **Date (UTC):** 2026-12-03T17:02:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bd5e57bd519a769b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_gauss_int_asymp.py`](src/verify_gauss_int_asymp.py), [`lean/GaussIntAsymp.lean`](lean/GaussIntAsymp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Claude Petit, Aline Roumy ([arXiv:2612.02553](https://arxiv.org/abs/2612.02553), *Asymptotic Approximation of a Gaussian Integral*) derive exact n -> inf asymptotics for the deficit 1 - J_n(alpha, gamma) with superlinear power decay n^{-(alpha^2 - 1)} for alpha > sqrt(2).

## Our Verified Contribution

1. **Universal Superlinear Decay-Exponent Proof (alpha^2 > 2 -> alpha^2 - 1 > 1) & Proportion Complement Window (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Parameter-Grid & Superlinear Decay Audit (Python `0/0/0`, `bd5e57bd519a769b`):** exact-Q/integer verification.
