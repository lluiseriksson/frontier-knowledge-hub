# Cycle #1993 — Symmetric $q$-Stability of Boolean Functions on $[1/2, 9]$ (`arXiv:2612.11578`)

- **Paper:** Adel Javanmard, Vahab Mirrokni, David P. Woodruff, *A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2,9]*, [`arXiv:2612.11578`](https://arxiv.org/abs/2612.11578) (`cs.IT`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_boolean_symmetric_q_stability.py`](./verify_boolean_symmetric_q_stability.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/BooleanSymmetricQStability.lean`](./lean/BooleanSymmetricQStability.lean)

## Verified Core Results
1. **Bonami–Beckner Hypercube Markov Kernel Conservation (`eq:Trho_intro`):** For noise flip probability $d = (1 - |\rho|)/2 \in [0, 1/2]$, transition probabilities $(1-d)^{n - d_H(x,y)} d^{d_H(x,y)}$ sum identically to $((1-d) + d)^n = 1$ across $\{-1,1\}^n$ and preserve mean $\mathbb{E}[T_\rho g] = \mathbb{E}[g] = 1/2$.
2. **Symmetric $q=9$ Extremal Dictator Bound & Symmetric Flip Invariance (`eq:sym_q_intro`, `eq:main_q9`):** For every balanced Boolean function $g$ ($n \le 4$) at rational $\rho$, $\mathbf{S}_{9,\mathrm{sym}}^{(\rho)}(g) = \mathbb{E}[(T_\rho g)^9 + (1 - T_\rho g)^9] \le d^9 + (1 - d)^9$, achieved with equality by 1-coordinate dictators $g(x) = \mathbf{1}[x_1 = 1]$; duality $\mathbf{S}_{q,\mathrm{sym}}(g) = \mathbf{S}_{q,\mathrm{sym}}(1-g)$ and endpoint lower bounds at $q=1/2$.
