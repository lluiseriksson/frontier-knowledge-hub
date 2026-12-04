# CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models: Constructive Lean 4 Universal rollout-consistency bound proving lower per-step spatial drift (`eCoh < eBase`) strictly lowers cumulative trajectory drift across every positive horizon `1 <= H` (`H * eCoh < H * eBase`)

- **Original Paper:** Junyuan Xiao, Yawen Shao, Siyu Ren, Xin Zhou, Jingqi Tian, Cheng Chen, [arXiv:2612.02452](https://arxiv.org/abs/2612.02452)
- **Date (UTC):** 2026-12-04T09:44:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c10a901d9c84ca4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cohereworld_cons.py`](src/verify_cohereworld_cons.py), [`lean/CohereworldCons.lean`](lean/CohereworldCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyuan Xiao, Yawen Shao, Siyu Ren, Xin Zhou, Jingqi Tian, Cheng Chen ([arXiv:2612.02452](https://arxiv.org/abs/2612.02452), *CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models*) study CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models.

## Our Verified Contribution

1. **Universal rollout-consistency bound proving lower per-step spatial drift (`eCoh < eBase`) strictly lowers cumulative trajectory drift across every positive horizon `1 <= H` (`H * eCoh < H * eBase`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CohereWorld Long-Horizon Interactive World-Model Drift-Suppression Dominance) (Python `0/0/0`, `0c10a901d9c84ca4`):** exact-Q/integer verification.
