# Cycle #2116 — Multi-Fidelity BO Regret & Autoregressive Discrepancy (`arXiv:2612.11493`)

- **Paper:** Yuru Cui, Yuxin Chen, *Non-Myopic Multi-Fidelity Bayesian Optimization via Direct Regret Optimization*, [`arXiv:2612.11493`](https://arxiv.org/abs/2612.11493) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_multifidelity_regret_coupling_gap.py`](./verify_multifidelity_regret_coupling_gap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MultifidelityRegretCouplingGap.lean`](./lean/MultifidelityRegretCouplingGap.lean)

## Verified Core Results
1. **Kennedy-O'Hagan Autoregressive Chain (`eq:ko`):** Exact rational checks on $f_1 = \delta_1$ and $f_\ell = \rho_{\ell-1} f_{\ell-1} + \delta_\ell$, proving the 3-level expansion $f_3 = \rho_2 \rho_1 \delta_1 + \rho_2 \delta_2 + \delta_3$.
2. **Simple Regret Non-Negativity & Budget Conservation (`eq:regret`, `eq:objective`):** Exact verification that $r_t = f_\star - \max_{\ell=M} f_M \ge 0$ decreases monotonically under observed history while cumulative cost $C_t = \sum c_{\ell_i}$ respects budget $C_t \le B$.
