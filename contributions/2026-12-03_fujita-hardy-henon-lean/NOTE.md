# Degenerate Hardy--Hénon Heat Equation (Fujita Critical Exponent): Constructive Lean 4 Universal Weight-Monotonicity & Dimension-Monotonicity of p_F(N, sig) = 1 + (2 + sig)/N & Zero-Axiom [] Kernel

- **Original Paper:** Amel Chouichi, Mohamed Majdoub, Slim Tayachi, [arXiv:2612.03797](https://arxiv.org/abs/2612.03797)
- **Date (UTC):** 2026-12-03T15:43:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3e227b38a903f8e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fujita_hardy_henon.py`](src/verify_fujita_hardy_henon.py), [`lean/FujitaHardyHenon.lean`](lean/FujitaHardyHenon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amel Chouichi, Mohamed Majdoub, and Slim Tayachi ([arXiv:2612.03797](https://arxiv.org/abs/2612.03797), *Fujita exponent and self-similar asymptotics for a degenerate Hardy-Hénon heat equation*) characterize the critical Fujita exponent separating finite-time blow-up from global self-similar solutions for degenerate Hardy--Hénon heat equations.

## Our Verified Contribution

1. **Universal Fujita Exponent Weight-Monotonicity (`sig1 < sig2 -> p_F(N, sig1) < p_F(N, sig2)`) & Dimension-Monotonicity (`N1 < N2 -> (N2+c)*N1 < (N1+c)*N2`) + Zero-Axiom `[]` `N = 3` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact critical-exponent sensitivity across Hardy, classical, and Hénon regimes.
2. **Exact-Q `N = 3` Hardy (`4/3`) < Classical (`5/3`) < Hénon (`2`) Audit (Python `0/0/0`):** certifies exact rational ordering.
