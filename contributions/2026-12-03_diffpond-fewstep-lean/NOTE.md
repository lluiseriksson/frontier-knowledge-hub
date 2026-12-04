# DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models: Constructive Lean 4 Universal rollout-acceleration identity proving online RL on a `tf`-step generator (`tf <= t_full`) across `R` rollouts saves exact `R * (t_full - tf)` denoising function evaluations

- **Original Paper:** Zhenglin Cheng, Peng Sun, Jun Xie, Jiacheng Liu, Jiaming Liu, Jiaqi Wang, [arXiv:2612.03900](https://arxiv.org/abs/2612.03900)
- **Date (UTC):** 2026-12-04T04:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc879b9a18d30ded`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diffpond_fewstep.py`](src/verify_diffpond_fewstep.py), [`lean/DiffpondFewstep.lean`](lean/DiffpondFewstep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenglin Cheng, Peng Sun, Jun Xie, Jiacheng Liu, Jiaming Liu, Jiaqi Wang ([arXiv:2612.03900](https://arxiv.org/abs/2612.03900), *DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models*) study DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models.

## Our Verified Contribution

1. **Universal rollout-acceleration identity proving online RL on a `tf`-step generator (`tf <= t_full`) across `R` rollouts saves exact `R * (t_full - tf)` denoising function evaluations (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DiffusionPOND Few-Step Online-RL Denoising-Rollout Cost Savings) (Python `0/0/0`, `bc879b9a18d30ded`):** exact-Q/integer verification.
