# Cycle #2022 — Operator-Graph Markov Kernels, Chapman–Kolmogorov & Bayesian Inference (`arXiv:2612.11708`)

- **Paper:** Nathan Steinle, Aaron Rossi, Pablo Misael Contreras Barron, Margherita Maria Ferrari, Samar Safi-Harb, *Operator-Graph Theory of Bayesian Networks: Applications to Binary Black Hole Population Inference and Model Classification*, [`arXiv:2612.11708`](https://arxiv.org/abs/2612.11708) (`math-ph`, `math.FA`, `math.OA`, `gr-qc`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_operator_graph_bayesian_networks.py`](./verify_operator_graph_bayesian_networks.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/OperatorGraphBayesianNetworks.lean`](./lean/OperatorGraphBayesianNetworks.lean)

## Verified Core Results
1. **Markov Push-Forward, Contraction & Chapman–Kolmogorov Composition (`lem:basic`, `eq:CK`):** Exact rational checks over finite state spaces verifying column/row stochastic kernel mass preservation $(T\nu)(\Omega_B) = \nu(\Omega_A)$, $L^1$ norm non-expansion $\|T\nu\|_1 \le \|\nu\|_1$, and associativity of kernel composition $k^{\mathrm{comp}}(x_A, x_C) = \sum_{x_B} k_2(x_B, x_C) k_1(x_A, x_B)$.
2. **Graph Extension–Marginalization & Affine Kernel Dependence (`lem:extension`, `eq:family_from_extension`, `cor:convex`, `thm:marg`):** Exact verification of $\Pi_{A\cup\{v\}\to\{v\}} \circ E_v^A = T_v \circ \Pi_{A\to\mathrm{Pa}(v)}$, convex mixture closure of Markov kernels $\lambda K_1 + (1-\lambda)K_2$, and affine linearity of joint root-to-leaf operator push-forward distributions.
