# Limits of Polynomial Converse Lyapunov Theory: Constructive Lean 4 Universal K=1 Quadratic Lyapunov Strict-Decrease Law, Universal Lipschitz-to-Decay Ratio Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Yuxiang Zhao, Tianqi Zhao, Ting Gan, [arXiv:2612.03890](https://arxiv.org/abs/2612.03890)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07fd11adf052894e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_converse_lyapunov_limits.py`](src/verify_converse_lyapunov_limits.py), [`lean/ConverseLyapunovLimits.lean`](lean/ConverseLyapunovLimits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxiang Zhao, Tianqi Zhao, and Ting Gan ([arXiv:2612.03890](https://arxiv.org/abs/2612.03890), *Limits of Polynomial Converse Lyapunov Theory: Global Nonexistence and Exponential Degree Complexity*) prove exponential degree complexity exp(Theta(L/lam)) for K > 1 while quadratic Lyapunov functions suffice when K = 1.

## Our Verified Contribution

1. **Universal `K = 1` Quadratic Lyapunov Strict-Decrease Law (`x != 0, lam > 0 -> V(x) = x^2 > 0 ∧ dV = -2*lam*x^2 < 0`), Universal Lipschitz-to-Decay Ratio Monotonicity (`chi = L/lam`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively quadratic stability at zero overshoot and strict `chi` sensitivity.
2. **Exact-Q Quadratic Lyapunov (`dV = -75/16`) & `chi` Scaling (`8 -> 16`) Audit (Python `0/0/0`):** certifies exact rational stability rates.
