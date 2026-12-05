# RulerEdit: Quantitative Image Editing via 3D Rulers: Constructive Lean 4 Universal 3D-Ruler Scale Linearity proving applying uniform scale `k : Int` to ruler endpoints `x1, x2` scales interval length linearly `k * x2 - k * x1 = k * (x2 - x1)` and preserves ordering when `1 <= k` and `x1 < x2`

- **Original Paper:** Jinglin Chen, Shiyi Zhang, Zetong Zhao, Shilin Ma, Yansong Tang, [arXiv:2612.06292](https://arxiv.org/abs/2612.06292)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`012672c2b2ad6868`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ruleredit_3d.py`](src/verify_ruleredit_3d.py), [`lean/Ruleredit3d.lean`](lean/Ruleredit3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinglin Chen, Shiyi Zhang, Zetong Zhao, Shilin Ma, Yansong Tang ([arXiv:2612.06292](https://arxiv.org/abs/2612.06292), *RulerEdit: Quantitative Image Editing via 3D Rulers*) study RulerEdit: Quantitative Image Editing via 3D Rulers.

## Our Verified Contribution

1. **Universal 3D-Ruler Scale Linearity proving applying uniform scale `k : Int` to ruler endpoints `x1, x2` scales interval length linearly `k * x2 - k * x1 = k * (x2 - x1)` and preserves ordering when `1 <= k` and `x1 < x2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RulerEdit 3D-Ruler Quantitative Editing Linear Scale-Homogeneity Law) (Python `0/0/0`, `012672c2b2ad6868`):** exact-Q/integer verification.
