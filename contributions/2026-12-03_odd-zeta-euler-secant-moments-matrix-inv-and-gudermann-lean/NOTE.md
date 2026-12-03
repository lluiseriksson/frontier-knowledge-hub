# Odd Zeta Values & Secant Kernel II (Euler-Secant Moments C_r & Gudermann Pairs): Zero-Axiom [] Lean 4 Exact Q[pi^2]-Matrix Inversion, Harmonic Odd-Sum Identity 2H_{2r} - H_r & Gudermann Algebra

- **Original Paper:** Jesse D. Wei & Guo Wei, [arXiv:2612.03572](https://arxiv.org/abs/2612.03572)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e87114b9a04b64d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_odd_zeta_euler_secant_moments.py`](src/verify_odd_zeta_euler_secant_moments.py), [`lean/OddZetaEulerSecantMoments.lean`](lean/OddZetaEulerSecantMoments.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jesse D. Wei and Guo Wei ([arXiv:2612.03572](https://arxiv.org/abs/2612.03572), *Odd zeta values and the secant kernel, II: Euler-secant moment constants and the arithmetic of Gudermann pairs*) introduce `C_r = int_0^{pi/2} (t^{2r} - (pi/2)^{2r}) sec(t) dt`, prove `zeta(2n + 1)` and `C_r` are explicit invertible `Q[pi^2]`-linear combinations of each other (`zeta(3) = -(2/7) C_1`, `zeta(5) = -(pi^2/31) C_1 + (2/93) C_2`), derive an exponentially convergent harmonic-beta series for `C_r`, and classify algebraic Gudermann pairs.

## Our Verified Contribution

1. **Zero-Axiom `[]` Exact `Q[pi^2]` Moment-Matrix Inversion, Exact Odd-Harmonic Cancellation `2*H_{2r} - H_r = 2 * sum 1/(2j-1)` & Universal Gudermann Identities (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact cleared-denominator verification of Wei-Wei's `zeta(3), zeta(5)` moment matrix, its exact inverse (`C_1 = -(7/2) zeta(3)`, `C_2 = -(21/4) pi^2 zeta(3) + (93/2) zeta(5)`), and leading-diagonal formula `(-1)^n 2^{2n} / ((2^{2n+1} - 1)(2n)!)` through `zeta(7)` (`-4/5715`); (b) exact rational telescoping step proving `2*H_{2r} - H_r = 2 * sum_{j=1}^r 1/(2j - 1)` identically for all `r >= 1`; and (c) universal algebraic Gudermann identities `(sec x)^2 - (tan x)^2 = 1` and `(sec x + tan x)*(sec x - tan x) = 1` for all rational half-angle parameters `t = p/q`.
2. **Exact 5x5 `Q[pi^2]` Lower-Triangular Matrix Inversion (`zeta(3)..zeta(11)`), Harmonic & Gudermann Audit (Python `0/0/0`):** Computes unsigned Euler numbers `|E_0..E_{10}|`, exact `5x5` matrix `M` (including newly derived `zeta(7) = -(5 pi^4/1524) C_1 + (pi^2/381) C_2 - (4/5715) C_3`) and its exact inverse `M^{-1}` (`M * M^{-1} = I_5`), 25 odd-harmonic identities, and 55 rational Gudermann pairs.
