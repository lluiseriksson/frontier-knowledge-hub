# Information-Exploration Duality Under Identification (`arXiv:2612.11287`)

- **Cycle:** `#1875` | **Contrib:** `#18386` | **Domain:** `stat.ME` (Statistical Decision Theory & Adaptive Experimentation)
- **Paper:** *Information-Exploration Duality Under Identification: Sharp Regret Constants, Probe-Variance Scaling*, `arXiv:2612.11287`
- **Python Verifier:** [`verify_information_exploration_duality_regret.py`](./verify_information_exploration_duality_regret.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/InformationExplorationDualityRegret.lean`](./lean/InformationExplorationDualityRegret.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Rate-Optimal Tapered Schedule & Sharp $\sqrt{2}$ Constant (`Prop. taper`):** Minimizing the information-exploration trade-off objective $F(v) = \sum_{t=1}^T \dots$ via $v_t = a^* / \sqrt{t}$ ($a^* = \sqrt{K/(2Ac)}$) achieves optimal regret $F(v) = \sqrt{2}\, c \sqrt{T} + O(\ln T)$ and asymptotic ratio $F(v) / (c\sqrt{T}) \to \sqrt{2}$.
2. **Finite-$T$ Phase Transition Threshold (`Prop. finiteH`):** On local Gaussian alternatives $|\theta - \theta_0| \le H T^{-1/4}$, boundary constant $H_{0,T} = H_0 (T/(T - 1))^{1/4}$ ($T \ge 2$) exceeds $H_0$ and converges monotonically downward to $H_0$ as $T \to \infty$.
3. **Harmonic Telescope Upper Brackets ($2\sqrt{T}$ Envelope):** Exact rational harmonic partial sums $\sum_{t=1}^T t^{-1/2}$ sandwiched strictly inside $[2(\sqrt{T+1}-1),\ 2\sqrt{T}-1]$ via discrete telescopic differences.
