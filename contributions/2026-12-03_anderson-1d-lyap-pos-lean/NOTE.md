# Exact Lyapunov exponent for a one-dimensional Anderson model: Constructive Lean 4 Universal localization-length monotonicity proving that if two positive Lyapunov exponents satisfy `g1 < g2` with fixed scale `g1 * l1 = g2 * l2` (`l1, l2 >= 1`), then stronger disorder strictly shrinks localization length (`l2 < l1`)

- **Original Paper:** S. Kh. Muminov, M. S. Bahovadinov, G. V. Shlyapnikov, [arXiv:2612.02778](https://arxiv.org/abs/2612.02778)
- **Date (UTC):** 2026-12-04T02:34:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcb38db1cd9c9252`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anderson_1d_lyap_pos.py`](src/verify_anderson_1d_lyap_pos.py), [`lean/Anderson1dLyapPos.lean`](lean/Anderson1dLyapPos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

S. Kh. Muminov, M. S. Bahovadinov, G. V. Shlyapnikov ([arXiv:2612.02778](https://arxiv.org/abs/2612.02778), *Exact Lyapunov exponent for a one-dimensional Anderson model*) study Exact Lyapunov exponent for a one-dimensional Anderson model.

## Our Verified Contribution

1. **Universal localization-length monotonicity proving that if two positive Lyapunov exponents satisfy `g1 < g2` with fixed scale `g1 * l1 = g2 * l2` (`l1, l2 >= 1`), then stronger disorder strictly shrinks localization length (`l2 < l1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (1D Anderson Model Exact Lyapunov-Exponent Inverse Localization-Length Ordering) (Python `0/0/0`, `fcb38db1cd9c9252`):** exact-Q/integer verification.
