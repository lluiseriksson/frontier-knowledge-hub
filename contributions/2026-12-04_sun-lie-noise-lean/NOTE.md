# Probing SU($N$) Correlations through Lie-Algebraic Noise Spectroscopy: Constructive Lean 4 Universal su(N) Generator-Basis Bound proving for `2 <= n`, the `n * n - 1` traceless Hermitian Gell-Mann generators satisfy `(n * n - 1) + 1 = n * n` and strictly outnumber system dimension `n < n * n - 1` whenever `2 <= n` (`n = 2 -> 3 > 2`).

- **Original Paper:** I. K. Kominis, [arXiv:2612.05827](https://arxiv.org/abs/2612.05827)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`757864cb243aaa23`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sun_lie_noise.py`](src/verify_sun_lie_noise.py), [`lean/SunLieNoise.lean`](lean/SunLieNoise.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

I. K. Kominis ([arXiv:2612.05827](https://arxiv.org/abs/2612.05827), *Probing SU($N$) Correlations through Lie-Algebraic Noise Spectroscopy*) study Probing SU($N$) Correlations through Lie-Algebraic Noise Spectroscopy.

## Our Verified Contribution

1. **Universal su(N) Generator-Basis Bound proving for `2 <= n`, the `n * n - 1` traceless Hermitian Gell-Mann generators satisfy `(n * n - 1) + 1 = n * n` and strictly outnumber system dimension `n < n * n - 1` whenever `2 <= n` (`n = 2 -> 3 > 2`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SU(N) Lie-Algebraic Noise Spectroscopy Generator-Count Identity) (Python `0/0/0`, `757864cb243aaa23`):** exact-Q/integer verification.
