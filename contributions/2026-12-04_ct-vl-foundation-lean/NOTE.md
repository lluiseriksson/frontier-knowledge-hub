# A generalizable vision-language CT foundation model for real-world clinical utility: Constructive Lean 4 Universal 3D CT volume scaling proving acquiring one extra axial slice of positive in-plane resolution `1 <= H, 1 <= W` adds exact `H * W` voxels (`(D + 1) * (H * W) = D * (H * W) + H * W`)

- **Original Paper:** Jiaxin Zhuang, Tao Li, Linshan Wu, Zhengrui Guo, Zelin Qiu, Qiang Ye, [arXiv:2612.02207](https://arxiv.org/abs/2612.02207)
- **Date (UTC):** 2026-12-04T09:44:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`573f0ced6cd25a09`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ct_vl_foundation.py`](src/verify_ct_vl_foundation.py), [`lean/CtVlFoundation.lean`](lean/CtVlFoundation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaxin Zhuang, Tao Li, Linshan Wu, Zhengrui Guo, Zelin Qiu, Qiang Ye ([arXiv:2612.02207](https://arxiv.org/abs/2612.02207), *A generalizable vision-language CT foundation model for real-world clinical utility*) study A generalizable vision-language CT foundation model for real-world clinical utility.

## Our Verified Contribution

1. **Universal 3D CT volume scaling proving acquiring one extra axial slice of positive in-plane resolution `1 <= H, 1 <= W` adds exact `H * W` voxels (`(D + 1) * (H * W) = D * (H * W) + H * W`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Vision-Language CT Foundation-Model Axial-Slice Voxel-Volume Law) (Python `0/0/0`, `573f0ced6cd25a09`):** exact-Q/integer verification.
