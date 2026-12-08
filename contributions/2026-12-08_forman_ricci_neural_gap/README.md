# Cycle #2006 — Forman–Ricci Curvature & Neural Ricci-Flow Gap Stopping Rule (`arXiv:2612.11657`)

- **Paper:** Alexandre Caro, Spiros Georgakopoulos, Sotiris Tasoulis, *Towards a new topological stopping criterion for Neural Networks using Ricci Flow: The Gap Rule*, [`arXiv:2612.11657`](https://arxiv.org/abs/2612.11657) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_forman_ricci_neural_gap.py`](./verify_forman_ricci_neural_gap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/FormanRicciNeuralGap.lean`](./lean/FormanRicciNeuralGap.lean)

## Verified Core Results
1. **Unweighted Forman–Ricci Edge Curvature & Global Sum Identity (`eq:Simplfied Forman`, `eq:Ricci Tensor`):** For graph edge $(u,v) \in E$, $\mathcal{R}_G(u,v) = 4 - \deg(u) - \deg(v)$ sums identically to $\mathrm{Ric}(G) = \sum_{(u,v)\in E} \mathcal{R}_G(u,v) = 4|E| - \sum_{v \in V} \deg(v)^2$.
2. **Cauchy–Schwarz Average Curvature Bound & Handshaking Lemma:** Since $\sum_{v\in V}\deg(v) = 2|E|$, Cauchy–Schwarz gives $|V|\sum_v \deg(v)^2 \ge 4|E|^2$, yielding sharp upper bound $\mathrm{Ric}(G) \le 4|E| - \frac{4|E|^2}{|V|}$, achieved with equality iff $G$ is regular (checked explicitly across $K_n, C_n, K_{a,b}$, trees, and bipartite neural layers).
3. **Discrete Ricci Flow Step Monotonicity (`eq:Ricci_flow`):** Edge metric evolution $g_n^{l+1} - g_n^l = -\alpha\,\mathcal{R}_G(g_n^l)$ preserves symmetry and stretches negative-curvature bottleneck bridges ($\mathcal{R}_G < 0$).
