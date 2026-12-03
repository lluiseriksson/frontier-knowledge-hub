# Odd Zeta Values and the Secant Kernel (DCT-IV Cyclotomic Approximants): Constructive Lean 4 Node-Pairing Symmetry, Real Cyclotomic Degree 2(p - 1) & Euler Factor >= 7/8

- **Original Paper:** Jesse D. Wei & Guo Wei, [arXiv:2612.03542](https://arxiv.org/abs/2612.03542)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`857ed38d54f6fc3a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_odd_zeta_secant_dct.py`](src/verify_odd_zeta_secant_dct.py), [`lean/OddZetaSecantDCT.lean`](lean/OddZetaSecantDCT.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jesse D. Wei and Guo Wei ([arXiv:2612.03542](https://arxiv.org/abs/2612.03542), *Odd zeta values and the secant kernel, I: Cyclotomic approximants from the discrete cosine transform*) sample the Euler-Dirichlet polynomial `P_{2n}(t)` (`P_{2n}'' = -P_{2n - 2}`) at DCT-IV nodes `theta_k = (2k - 1) pi / (4m)` with secant weights `c_k = (1/m) sec(theta_k)`, obtaining approximants `A_{n, p}` generating `Q(omega_{8p})^+` of degree `2(p - 1)` and block-sign error `<= (4m - 1)^{-2n} / (2n)`.

## Our Verified Contribution

1. **DCT-IV Node-Pairing Symmetry, Real Cyclotomic Degree `2(p - 1)` & Odd-Zeta Euler Factor `>= 7/8` (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact DCT-IV node pairing `(2*k - 1) + (2*(m + 1 - k) - 1) = 2*m` (`theta_k + theta_{m + 1 - k} = pi/2`) for ALL `1 <= k <= m`; (b) exact real cyclotomic degree `4*(p - 1) / 2 = 2*(p - 1) >= 4` for all odd primes `p >= 3`; and (c) exact odd-zeta Euler factor lower bound `7 * 2^{2n + 1} <= 8 * (2^{2n + 1} - 1)` (`1 - 2^{-(2n + 1)} >= 7/8`, sharp at `n = 1` for `zeta(3)`) for ALL `n >= 1`!
2. **247-Case Cyclotomic Degree, `P_{2n}'' = -P_{2n - 2}` & Block-Sign Tail Audit (Python `0/0/0`):** Verifies `phi(8p)/2 == 2*(p - 1)` on all `24` odd primes `< 100`, `210` DCT-IV pairings, `7` symbolic `P_{2n}'' = -P_{2n - 2}` recurrences, and `6` rational block-sign tail bounds for `zeta(3), zeta(5)`.
