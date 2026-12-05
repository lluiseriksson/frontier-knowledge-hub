# Sweep #5745 — RulerEdit: Quantitative Image Editing via 3D Rulers: Constructive Lean 4 Universal 3D-Ruler Scale Linearity proving applying uniform scale `k : Int` to ruler endpoints `x1, x2` scales interval length linearly `k * x2 - k * x1 = k * (x2 - x1)` and preserves ordering when `1 <= k` and `x1 < x2` (`arXiv:2612.06292`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Jinglin Chen, Shiyi Zhang, Zetong Zhao, Shilin Ma, Yansong Tang ([arXiv:2612.06292](https://arxiv.org/abs/2612.06292))
- **Contribution:** `contributions/2026-12-04_ruleredit-3d-lean` (#5569)
- **Verification:** Python `0/0/0` (`012672c2b2ad6868`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3D-Ruler Scale Linearity proving applying uniform scale `k : Int` to ruler endpoints `x1, x2` scales interval length linearly `k * x2 - k * x1 = k * (x2 - x1)` and preserves ordering when `1 <= k` and `x1 < x2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RulerEdit 3D-Ruler Quantitative Editing Linear Scale-Homogeneity Law) (`0/0/0`):** exact arithmetic audit (`012672c2b2ad6868`).
