# Cycle #2082 — Zero-Hyperparameter Token-Level RLVR Credit Conservation & Directional Gap (`arXiv:2612.11646`)

- **Paper:** Jinyuan Zhang, *Outcome-Gated Reread Credit: Zero-Hyperparameter Token-Level Credit Assignment for Grounded RLVR*, [`arXiv:2612.11646`](https://arxiv.org/abs/2612.11646) (`cs.AI`, `cs.CL`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_outcome_gated_reread_rlvr_credit.py`](./verify_outcome_gated_reread_rlvr_credit.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/OutcomeGatedRereadRlvrCredit.lean`](./lean/OutcomeGatedRereadRlvrCredit.lean)

## Verified Core Results
1. **Centered Credit Weight Conservation & Boundedness (`prop:conservation`):** Exact rational verification that `w_{it} = 1 + p_{it} - p_bar_i` obeys `sum_{t=1}^T w_{it} = T` (mean weight `1`), `w_{it} in [0, 2]`, and degenerate invariance `w_{it} = 1` when probabilities are uniform.
2. **Directional Credit Gap (`thm:snr`, `main.tex`):** Exact check that `(1/T) sum (w_t - 1) e_t == alpha (1 - alpha) (mu_E - mu_S)` where `alpha = |E| / T`.
