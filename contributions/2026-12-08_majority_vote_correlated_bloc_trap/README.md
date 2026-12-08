# Cycle #2036 — Majority Vote Correlated-Bloc Trap & Non-Identifiability (`arXiv:2612.11523`)

- **Paper:** Zijia Wang, Linfeng He, Wenhao Hui, Haoran Liu, Yufei Luo, *When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols*, [`arXiv:2612.11523`](https://arxiv.org/abs/2612.11523) (`cs.MA`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_majority_vote_correlated_bloc_trap.py`](./verify_majority_vote_correlated_bloc_trap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MajorityVoteCorrelatedBlocTrap.lean`](./lean/MajorityVoteCorrelatedBlocTrap.lean)

## Verified Core Results
1. **Correlated-Bloc Trap & Joint-Agreement Precision Formula (`prop:bloc`, `eq:precision`):** Exact finite-distribution verification that when $b > K/2$ judges form a perfectly correlated bloc with accuracy $\beta$, panel majority equals the bloc ($a_{\mathrm{maj}} = \beta$) strictly trailing any external judge with accuracy $\alpha > \beta$, and exact conditional precision obeys $\mathbb{P}(Y = V_A \mid V_A = V_B) = \frac{1 - e_A - e_B + q}{1 - e_A - e_B + 2q}$.
2. **Observable Vote Non-Identifiability Witness (`thm:nonid`, `thm:majsingle`):** Explicit construction of distinct worlds sharing identical balanced labels and observable joint vote marginal distributions $\mathbb{P}(V_A, V_B)$ yet achieving different true agreement accuracies.
