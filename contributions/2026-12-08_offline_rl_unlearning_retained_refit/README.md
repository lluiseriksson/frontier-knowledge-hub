# Cycle #2076 — Offline RL Unlearning Exact Retained-Data LSTD Refit & Suppression Lower Bound (`arXiv:2612.11626`)

- **Paper:** Mohammad Jaminur Islam, Saminur Islam, *Value Suppression Is Not Evidence of Deletion: Auditing Offline RL Unlearning Against Retained-Data Retraining*, [`arXiv:2612.11626`](https://arxiv.org/abs/2612.11626) (`cs.LG`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_offline_rl_unlearning_retained_refit.py`](./verify_offline_rl_unlearning_retained_refit.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/OfflineRlUnlearningRetainedRefit.lean`](./lean/OfflineRlUnlearningRetainedRefit.lean)

## Verified Core Results
1. **Exact Retained-Data LSTD Subtraction Identity (`thm:exact`, `Appendix2027.tex`):** Exact rational matrix/vector checks that removing forget-set transitions `F` satisfies `A_r = A_D - A_F`, `b_r = b_D - b_F`, `w_r = (A_r + lambda I)^{-1} b_r == w_{from-scratch(D \ F)}`, and two-factor identity `A_r_bar (w_r - w) = g(F)`.
2. **Suppression Rule Parameter-Distance Lower Bound (`cor:bound`):** Exact Cauchy-Schwarz check on `||w_tilde - w_r||_2 * ||u_F||_2 >= B_F(w_r) - tau` whenever `B_F(w_tilde) <= tau`.
