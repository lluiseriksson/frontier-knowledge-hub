# Mean-Field FBSDE with Jumps under Model Uncertainty: Robust Maximum Principle & Coupled Riccati Factorization (Cycle #1481)

- **Source paper:** `arXiv:2612.07736` (*Maximum principle for mean-field forward-backward stochastic systems with jumps under model uncertainty*, Juan Li, Yanwei Li, Wei Peng)
- **Verification suite:** [verify_mean_field_fbsde_jump_uncertainty.py](verify_mean_field_fbsde_jump_uncertainty.py) (exact `fractions.Fraction`, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [MeanFieldFbsdeJumpUncertainty.lean](lean/MeanFieldFbsdeJumpUncertainty.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

1. **Worst-Case Mixture Saddle Point & Regimes Equalization (Theorem 4.1):**
   Over discrete ambiguity $\Theta = \{1, 2\}$ with probability family $\mathcal{Q} = \{\mathbb{Q}^\ell : \ell \in [0, 1]\}$, the minimax objective $J(u) = \sup_{\ell \in [0,1]}\{\ell m_1 + (1-\ell) m_2\} = \max(m_1, m_2)$ collapses to $\bar{\ell}^* \in [0, 1]$ satisfying $\max(\bar{m}_1^{\bar{\ell}^*}, \bar{m}_2^{\bar{\ell}^*}) = \bar{\ell}^* \bar{m}_1^{\bar{\ell}^*} + (1 - \bar{\ell}^*) \bar{m}_2^{\bar{\ell}^*}$, either at the endpoints $\bar{\ell}^* \in \{0, 1\}$ or at the intermediate-value crossing $\bar{m}_1^{\bar{\ell}^*} = \bar{m}_2^{\bar{\ell}^*}$.

2. **Exact Telescoping Riccati Difference Identity (Eq. `eq:P-P`):**
   Between any two mixture weights $\bar{\ell}, \bar{\ell}' \in [0, 1]$, the quadratic feedback terms $\mathcal{R}(\bar{\ell}) = (\Gamma^{1,\bar{\ell}})^T (\Pi^{\bar{\ell}})^{-1} \Gamma^{1,\bar{\ell}}$ satisfy the exact algebraic telescoping law:
   $$-\Big((\Gamma^{1,\bar{\ell}})^T (\Pi^{\bar{\ell}})^{-1} \Gamma^{1,\bar{\ell}} - (\Gamma^{1,\bar{\ell}'})^T (\Pi^{\bar{\ell}'})^{-1} \Gamma^{1,\bar{\ell}'}\Big)
   = -\widehat{\Gamma}^T (\Pi^{\bar{\ell}})^{-1} \Gamma^{1,\bar{\ell}} + (\Gamma^{1,\bar{\ell}'})^T (\Pi^{\bar{\ell}})^{-1} \widehat{\Pi} (\Pi^{\bar{\ell}'})^{-1} \Gamma^{1,\bar{\ell}} - (\Gamma^{1,\bar{\ell}'})^T (\Pi^{\bar{\ell}'})^{-1} \widehat{\Gamma},$$
   where $\widehat{P}^1 = P^{1,\bar{\ell}} - P^{1,\bar{\ell}'}$, $\widehat{\Gamma} = \Gamma^{1,\bar{\ell}} - \Gamma^{1,\bar{\ell}'}$, and $\widehat{\Pi} = \Pi^{\bar{\ell}} - \Pi^{\bar{\ell}'}$, with strict invertibility $\Pi_t \ge \delta > 0$ preserved under `(H9)`.

3. **Discrete Mean-Field Jump-Diffusion Adjoint Duality & Lifted Lions Convexity:**
   Discrete $T$-step coupled FBSDE with binary jump marks preserves the exact backward-forward telescoping identity connecting terminal condition $\Psi_\theta(T)\Delta x_T + K_\theta(T)\Delta y_T - K_\theta(0)\Delta y_0$ with Hamiltonian gradient sums $\sum_t \Pi_\theta(t)\Delta u_t$ and lifted Lions derivative differences $\mathbb{E}[\partial_\mu f(\mathbb{P}_{\bar{x}}, \bar{x})\Delta x]$ under convexity (Definition 2.1, Theorem 3.3).
