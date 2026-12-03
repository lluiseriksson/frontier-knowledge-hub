# Abstract Picard Principle with Fractional-Factorial Convergence Lambda^n / (n!)^theta: Constructive Lean 4 Universal Half-Ratio Tail Wall, Contraction Persistence & Zero-Axiom [] Threshold Kernel

- **Original Paper:** Jinlong Wei, Junhao Hu, Guangying Lv & Chenggui Yuan, [arXiv:2612.04230](https://arxiv.org/abs/2612.04230)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11728f6d574cac5e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fractional_factorial_picard.py`](src/verify_fractional_factorial_picard.py), [`lean/FractionalFactorialPicard.lean`](lean/FractionalFactorialPicard.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinlong Wei, Junhao Hu, Guangying Lv, and Chenggui Yuan ([arXiv:2612.04230](https://arxiv.org/abs/2612.04230), *An abstract Picard principle with fractional-factorial convergence and applications to stochastic equations*) establish fixed-point existence and uniqueness for nonlinear maps whose `n`-th iterate Lipschitz constant decays as `Lambda^n / (n!)^theta` (`theta > 0`).

## Our Verified Contribution

1. **Universal Fractional-Factorial Half-Ratio Tail Wall, Contraction Persistence & Zero-Axiom `[]` Threshold Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for EVERY `Lambda, k, n : Nat` (representing `theta = 1/k`): (a) universal half-ratio tail-contraction wall: whenever `(2*Lambda)^k <= n + 1`, `2^k * Lambda^{k*(n+1)} <= (n+1) * Lambda^{k*n}` (proving consecutive Picard term ratio `<= 1/2` and geometric tail convergence!); (b) universal contraction persistence: once `Lambda^{k*n0} < n0!` with `Lambda^k <= n0 + 1`, strict contraction `Lambda^{k*(n0 + m)} < (n0 + m)!` holds for EVERY `m : Nat`; and (c) **ZERO-AXIOM `[]`** exact minimal contraction thresholds `N_0` (`(k=1, L=2 -> 4)`, `(k=1, L=3 -> 7)`, `(k=2, L=2 -> 9)`).
2. **Exact Multi-`(k, Lambda)` Contraction Threshold & Rational Cauchy Tail-Sum Audit (Python `0/0/0`):** Computes exact `N_0` and `N_half = (2*Lambda)^k` across `k in {1, 2, 3}, Lambda in {1, 2, 3}` and verifies exact rational geometric tail bounds for `theta = 1` and `theta = 1/2`.
