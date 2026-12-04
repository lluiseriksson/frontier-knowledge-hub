# Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition: Constructive Lean 4 Universal multiscale horizon-reduction theorem proving that decomposing `H = k * s + r` into `k` macro-subgoals of stride `s >= 1` strictly compresses planning depth (`k <= H`) with exact macro-compression gap `k * (s - 1) + r`

- **Original Paper:** Jiazhe Hu, Donghai Hong, Jingqi Wang, Chenlong Song, Yaodong Yang, Juntao Dai, [arXiv:2612.03235](https://arxiv.org/abs/2612.03235)
- **Date (UTC):** 2026-12-04T02:34:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`79f08809213dfe94`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_midjepa_goal_decomp.py`](src/verify_midjepa_goal_decomp.py), [`lean/MidjepaGoalDecomp.lean`](lean/MidjepaGoalDecomp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiazhe Hu, Donghai Hong, Jingqi Wang, Chenlong Song, Yaodong Yang, Juntao Dai ([arXiv:2612.03235](https://arxiv.org/abs/2612.03235), *Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition*) study Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition.

## Our Verified Contribution

1. **Universal multiscale horizon-reduction theorem proving that decomposing `H = k * s + r` into `k` macro-subgoals of stride `s >= 1` strictly compresses planning depth (`k <= H`) with exact macro-compression gap `k * (s - 1) + r` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mid-JEPA Multiscale Goal-Decomposition Planning Horizon Compression) (Python `0/0/0`, `79f08809213dfe94`):** exact-Q/integer verification.
