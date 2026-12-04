# Sweep #3802 — CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models: Constructive Lean 4 Universal rollout-consistency bound proving lower per-step spatial drift (`eCoh < eBase`) strictly lowers cumulative trajectory drift across every positive horizon `1 <= H` (`H * eCoh < H * eBase`) (`arXiv:2612.02452`)

- **Date (UTC):** 2026-12-04T09:44:07Z
- **Original author(s):** Junyuan Xiao, Yawen Shao, Siyu Ren, Xin Zhou, Jingqi Tian, Cheng Chen ([arXiv:2612.02452](https://arxiv.org/abs/2612.02452))
- **Contribution:** `contributions/2026-12-04_cohereworld-cons-lean` (#3702)
- **Verification:** Python `0/0/0` (`0c10a901d9c84ca4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal rollout-consistency bound proving lower per-step spatial drift (`eCoh < eBase`) strictly lowers cumulative trajectory drift across every positive horizon `1 <= H` (`H * eCoh < H * eBase`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CohereWorld Long-Horizon Interactive World-Model Drift-Suppression Dominance) (`0/0/0`):** exact arithmetic audit (`0c10a901d9c84ca4`).
