# Posterior-Width UCB: Nearly Tight Bayesian Cumulative Regret Bound via Sharp Exploration Coefficient (`arXiv:2612.11358`)

- **Cycle:** `#1851` | **Contrib:** `#18362` | **Domain:** `stat.ML` (Machine Learning & Statistical Learning Theory)
- **Paper:** *Posterior-Width UCB: Nearly Tight Bayesian Cumulative Regret Bound via Sharp Exploration Coefficient*, `arXiv:2612.11358`
- **Python Verifier:** [`verify_posterior_width_ucb_regret.py`](./verify_posterior_width_ucb_regret.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/PosteriorWidthUcbRegret.lean`](./lean/PosteriorWidthUcbRegret.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Normalized Polynomial Covering & Information Gain (`Lem. poly`, `Lem. projection`):** Normalized polynomial maps $U \subset S^{m-1}$ of degree $\le p \ge 1$ satisfy covering number bounds $N(U, \epsilon) \le (400 p / \epsilon)^{2d}$ and local rank-$R_0$ projection variance $\sum_{t \in I} v_t^2 \le C_{\lambda, R_0}[L_T + N u(r)]$.
2. **Sharp Worst-Case Posterior Width & Simultaneous Confidence Band (`Thm. width`, `Cor. band`):** Upper posterior envelopes concentrate with sub-Gaussian tails $\mathbb{P}(W_H > w_k(n) + u \mid H) \le e^{-u^2/2}$ and sharp simultaneous exploration coefficient $c_k(n,\eta) \asymp w_k(n) + \sqrt{2\log(1/\eta)}$.
3. **Posterior-Width UCB Regret Decomposition:** Verified exact posterior variance shrinkage $(1 + \lambda^{-1} v_t^2)^{-1}$ under rank-1 Bayesian Gaussian-process Sherman-Morrison updates and UCB regret telescope inequality $f(x^*) - f(x_t) \le 2 c_t \sigma_{t-1}(x_t)$.
