# Cycle #2102 — Imitation, Rejection Sampling & Centered RL Gradient Weight Ordering (`arXiv:2612.11691`)

- **Paper:** Liang Yue, Lekai Chen, Alvaro Velasquez, Eric A. Vance, Ashutosh Trivedi, *Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own*, [`arXiv:2612.11691`](https://arxiv.org/abs/2612.11691) (`cs.LG`, `cs.AI`, `cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_imitation_selection_entrenchment_weights.py`](./verify_imitation_selection_entrenchment_weights.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ImitationSelectionEntrenchmentWeights.lean`](./lean/ImitationSelectionEntrenchmentWeights.lean)

## Verified Core Results
1. **Per-Update Gradient Sensitivity Weights (`sec_main.tex`):** Exact rational verification comparing:
   - Imitation: `w_imit(p) = 1 - p`
   - Rejection sampling (`k` draws): `w_rej(p, k) = (1 - (1 - p)^k)(1 - p) <= w_imit(p)`
   - Centered RL (`k >= 2` draws): `w_RL(p, k) = ((k - 1)/k) p (1 - p) <= w_rej(p, k)` cleanly for all `p in (0, 1)` and `k = 2, 3, 4`!
