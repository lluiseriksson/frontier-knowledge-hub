# Cycle #1996 — Space & Time Optimal $O(\Delta)$-Colouring Population Protocols (`arXiv:2612.11611`)

- **Paper:** Joel Rybicki, Jakob Solnerzik, *A Space and Time Optimal Population Protocol for O(\Delta)-Colouring Graphs*, [`arXiv:2612.11611`](https://arxiv.org/abs/2612.11611) (`cs.DC`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pop_protocol_graph_coloring.py`](./verify_pop_protocol_graph_coloring.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/PopProtocolGraphColoring.lean`](./lean/PopProtocolGraphColoring.lean)

## Verified Core Results
1. **Geometric Edge-Conflict Drift & Absorbing Markov Convergence (`eq: drift lemma 1`, `lemma:simple-drift-bound`):** When monochromatic edge count $\Phi_t = \sum_{e \in E} \mathbf{1}[\mathcal{E}_t(e)] \le M$ satisfies $\mathbb{E}[\Phi_t - \Phi_{t+1} \mid \Phi_t] \ge \delta \Phi_t$ with $\delta = \frac{\alpha - 1}{\alpha m} \in (0,1)$ ($|\mathcal{C}| = \alpha \Delta \ge 2$), exact rational Bernoulli tail bounds establish $(1 - \delta)^k \le (1 + k\delta)^{-1}$ and exponential tail decay $(1-\delta)^{t^*-1} M \le 1/n$.
2. **Exact Conflict-Removal Probability on Random Colour Updates:** When an endpoint chooses uniformly from $|\mathcal{C}| = \alpha\Delta$ colours outside its neighbour conflicts, monochromatic survival is $1/|\mathcal{C}|$ and per-step expected conflict reduction on an active edge is at least $(\alpha - 1)/(\alpha m)$.
