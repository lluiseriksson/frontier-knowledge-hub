# formal-papers-2026: Optimistic Training and Convergence of Q-Learning (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mehta-Meyn), [github:google-deepmind/formal-papers-2026/2602.06146](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06146)
- **Date (UTC):** 2026-12-16T04:29:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70b009232803b343`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_optimistic_q_learning_conv.py`](src/verify_gdm_optimistic_q_learning_conv.py), [`lean/GdmOptimisticQLearningConv.lean`](lean/GdmOptimisticQLearningConv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06146](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06146)) formalizes Mehta and Meyn's optimistic training and convergence of Q-learning in Lean 4.

## Our Verified Contribution

1. **Universal Bellman-ODE Stochastic-Approximation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Optimistic Q-Learning Convergence Audit (Python `0/0/0`, `70b009232803b343`):** exact rational/integer audit.
