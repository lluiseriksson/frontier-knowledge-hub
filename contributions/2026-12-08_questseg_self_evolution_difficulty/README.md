# Cycle #2093 — QuestSeg Self-Evolution Curriculum Difficulty Curve & Majority Consensus Bounds (`arXiv:2612.11670`)

- **Paper:** Yueyang Li, Lingyu Lyu, Deyi Ji et al., *QuestSeg: Learning to Ask and Answer for Reasoning Segmentation Through Self-Evolution*, [`arXiv:2612.11670`](https://arxiv.org/abs/2612.11670) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_questseg_self_evolution_difficulty.py`](./verify_questseg_self_evolution_difficulty.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/QuestsegSelfEvolutionDifficulty.lean`](./lean/QuestsegSelfEvolutionDifficulty.lean)

## Verified Core Results
1. **Curriculum Difficulty Kernel (`eq:supp-ttcs-difficulty`):** Exact rational proof that `4 c (1 - c) in [0, 1]` for all accuracy ratios `c in [0, 1]`, attaining its unique maximum `1` at `c = 1/2` (`1 - 4c(1-c) = (2c - 1)^2 >= 0`).
2. **Majority Consensus Selector & Ternary Reward Bounds (`4_method.tex`, `eq:sreward`):** Exact checks on `s = 1[c_d >= 1 - c_d /\ c_d >= c_q]` (`c_d >= 1/2`) and bounded ternary reward `r_S in {-1, 0, 1}`.
