# Cycle #2167 — Counterfactual Direct vs. Actor-Reaction Effect Decomposition (`arXiv:2612.11367`)

- **Paper:** John Donaghy, *Realistic but Not Reactive? Decomposing How Learned World Models Predict the Effects of an Agent's Actions on Other Actors*, [`arXiv:2612.11367`](https://arxiv.org/abs/2612.11367) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_counterfactual_reaction_decomp.py`](./verify_counterfactual_reaction_decomp.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CounterfactualReactionDecomp.lean`](./lean/CounterfactualReactionDecomp.lean)

## Verified Core Results
1. **Counterfactual Mediation Identity (`T = D + R`):** Exact cancellation verification that total effect $T = F_b(a) - N_b$, direct effect $D = Z_b(a) - N_b$, and reaction effect $R = T - D = F_b(a) - Z_b(a)$ are independent of the null baseline $N_b$ in $R$.
2. **Kendall's Tau Concordance Bounds:** Exact rational checks on rank correlation numerator $n_c - n_d$ normalized bounds $|n_c - n_d| \le n_c + n_d$ under tie counts $t_1, t_2 \ge 0$.
