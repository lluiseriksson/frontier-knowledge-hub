# Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models: Constructive Lean 4 Universal rollout-depth savings proving reward fine-tuning at shallow loop depth (`dTr < dDep`) strictly cuts total forward-backward loop passes across `1 <= N` rollouts (`N * dTr < N * dDep`)

- **Original Paper:** Boshi Zhang, SiYuan Ma, Yudong Gao, Yutian Zhang, Fenghua Zhang, Xiaojin Huang, [arXiv:2612.03067](https://arxiv.org/abs/2612.03067)
- **Date (UTC):** 2026-12-04T04:51:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`97f70d218997b08b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shallow_loop_ft.py`](src/verify_shallow_loop_ft.py), [`lean/ShallowLoopFt.lean`](lean/ShallowLoopFt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Boshi Zhang, SiYuan Ma, Yudong Gao, Yutian Zhang, Fenghua Zhang, Xiaojin Huang ([arXiv:2612.03067](https://arxiv.org/abs/2612.03067), *Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models*) study Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models.

## Our Verified Contribution

1. **Universal rollout-depth savings proving reward fine-tuning at shallow loop depth (`dTr < dDep`) strictly cuts total forward-backward loop passes across `1 <= N` rollouts (`N * dTr < N * dDep`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Looped-Model Shallow-Training vs Deep-Deployment RFT Compute Savings) (Python `0/0/0`, `97f70d218997b08b`):** exact-Q/integer verification.
