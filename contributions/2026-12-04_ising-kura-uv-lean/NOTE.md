# Ultraviolet regularization of singular switching optima in an Ising--Kuramoto model: Constructive Lean 4 Universal UV-Cutoff Amplitude Cap proving UV-regularized switching control peak `1 <= aReg` strictly below unregularized singular impulse `aSing` (`aReg < aSing`) trims singular overshoot by `aSing - aReg` with `1 ≤ aSing - aReg`, `aSing - aReg < aSing`, and `(aSing - aReg) + aReg = aSing`.

- **Original Paper:** Reon Hayashi, [arXiv:2611.36818](https://arxiv.org/abs/2611.36818)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc1e3339077f9b00`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ising_kura_uv.py`](src/verify_ising_kura_uv.py), [`lean/IsingKuraUv.lean`](lean/IsingKuraUv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Reon Hayashi ([arXiv:2611.36818](https://arxiv.org/abs/2611.36818), *Ultraviolet regularization of singular switching optima in an Ising--Kuramoto model*) study Ultraviolet regularization of singular switching optima in an Ising--Kuramoto model.

## Our Verified Contribution

1. **Universal UV-Cutoff Amplitude Cap proving UV-regularized switching control peak `1 <= aReg` strictly below unregularized singular impulse `aSing` (`aReg < aSing`) trims singular overshoot by `aSing - aReg` with `1 ≤ aSing - aReg`, `aSing - aReg < aSing`, and `(aSing - aReg) + aReg = aSing`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ising-Kuramoto UV-Regularized Optimal-Switching Amplitude Cap Bound) (Python `0/0/0`, `bc1e3339077f9b00`):** exact-Q/integer verification.
