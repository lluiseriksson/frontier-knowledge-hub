# Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models: Constructive Lean 4 Universal diversity-preserving schedule bound proving keeping at least one early diversity-forming step unperturbed (`1 <= tFree`) in `tFree + tRL = T` strictly limits RL-guided steps below full horizon (`tRL < T`)

- **Original Paper:** Runguo Li, Zijia Wang, Minglei Wang, Aizierjiang Aiersilan, Liang He, Xi Xiao, [arXiv:2612.02142](https://arxiv.org/abs/2612.02142)
- **Date (UTC):** 2026-12-04T09:44:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c32d7a844c5b5a5a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_late_act_rl_flow.py`](src/verify_late_act_rl_flow.py), [`lean/LateActRlFlow.lean`](lean/LateActRlFlow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Runguo Li, Zijia Wang, Minglei Wang, Aizierjiang Aiersilan, Liang He, Xi Xiao ([arXiv:2612.02142](https://arxiv.org/abs/2612.02142), *Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models*) study Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models.

## Our Verified Contribution

1. **Universal diversity-preserving schedule bound proving keeping at least one early diversity-forming step unperturbed (`1 <= tFree`) in `tFree + tRL = T` strictly limits RL-guided steps below full horizon (`tRL < T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Late-Activation RL-Tuned Flow-Model ODE Schedule Partition Law) (Python `0/0/0`, `c32d7a844c5b5a5a`):** exact-Q/integer verification.
