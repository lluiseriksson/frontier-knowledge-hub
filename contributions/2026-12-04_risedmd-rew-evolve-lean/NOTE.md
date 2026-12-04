# RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization: Constructive Lean 4 Universal self-evolution reward gain proving two consecutive strictly improving distillation rounds (`r0 < r1` and `r1 < r2`) accumulate total reward gain additively (`r2 - r0 = (r2 - r1) + (r1 - r0)`)

- **Original Paper:** Yixiang Zhou, An Zhao, Xuanyi Liu, Zejian Li, Yuxiang Xu, Qi Zhu, [arXiv:2612.01483](https://arxiv.org/abs/2612.01483)
- **Date (UTC):** 2026-12-04T09:45:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`932034b297012b21`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_risedmd_rew_evolve.py`](src/verify_risedmd_rew_evolve.py), [`lean/RisedmdRewEvolve.lean`](lean/RisedmdRewEvolve.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yixiang Zhou, An Zhao, Xuanyi Liu, Zejian Li, Yuxiang Xu, Qi Zhu ([arXiv:2612.01483](https://arxiv.org/abs/2612.01483), *RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization*) study RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization.

## Our Verified Contribution

1. **Universal self-evolution reward gain proving two consecutive strictly improving distillation rounds (`r0 < r1` and `r1 < r2`) accumulate total reward gain additively (`r2 - r0 = (r2 - r1) + (r1 - r0)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RISE-DMD Self-Evolving Reward-Distillation Monotonicity) (Python `0/0/0`, `932034b297012b21`):** exact-Q/integer verification.
