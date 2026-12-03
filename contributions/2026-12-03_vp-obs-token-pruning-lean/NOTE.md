# VP-OBS Visual Token Pruning with Optimal Brain Surgeon: Constructive Lean 4 Universal OBS Compensation vs Naive Pruning Savings (b*y0)^2 > 0, Universal Attention-Normalization Conservation & Zero-Axiom [] OBS Kernel

- **Original Paper:** Shiwen Wang, Pengxiang Zhao, Xing Li, Xianzhi Yu, Yaoyuan Wang et al., [arXiv:2612.03959](https://arxiv.org/abs/2612.03959)
- **Date (UTC):** 2026-12-03T13:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`880a4bf1cb6145a1`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_vp_obs_token_pruning.py`](src/verify_vp_obs_token_pruning.py), [`lean/VpObsTokenPruning.lean`](lean/VpObsTokenPruning.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shiwen Wang, Pengxiang Zhao, Xing Li, Xianzhi Yu, Yaoyuan Wang, et al. ([arXiv:2612.03959](https://arxiv.org/abs/2612.03959), *VP-OBS: Visual Token Pruning with Multi-Objective Optimal Brain Surgeon*) couple visual token deletion with OBS quadratic compensation and attention reweighting.

## Our Verified Contribution

1. **Universal OBS Compensation vs Naive Deletion Error Savings `a*(c*y0^2) - (a*c - b^2)*y0^2 = (b*y0)^2 > 0` (`b*y0 != 0`), Universal Attention-Normalization Reweighting Conservation & Zero-Axiom `[]` OBS Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why OBS compensation strictly beats naive pruning whenever tokens correlate.
2. **2-Token Hessian OBS (`44/5 < 16`, Saving `36/5`) & Attention Reweighting Conservation (`sum = 1`) Audit (Python `0/0/0`):** certifies exact rational pruning optimality.
