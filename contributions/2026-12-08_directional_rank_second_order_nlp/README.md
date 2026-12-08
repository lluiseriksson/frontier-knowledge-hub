# Directional Rank Conditions and Second-Order Optimality in NLP (`arXiv:2612.11373`)

Pure-stdlib exact linear/quadratic verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of C-CRSC second-order Hessian invariance $d^\top(\sum \alpha_i \nabla^2 h_i + \sum \beta_j \nabla^2 g_j) d = 0$ and MFCQ-reducibility critical cones (arXiv:2612.11373):

- Exact $\mathbb{Q}$ verification of multiplier-dependent gradient cancellations $\sum \alpha_i \nabla h_i + \sum \beta_j \nabla g_j = 0$, zero-Hessian directional forms on constant-rank level curves $\xi'(0) = d$, and SSOC positivity.

## Files
- `verify_directional_rank_second_order_nlp.py` — pure-stdlib zero-float C-CRSC second-order verifier.
- `lean/DirectionalRankSecondOrderNlp.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
