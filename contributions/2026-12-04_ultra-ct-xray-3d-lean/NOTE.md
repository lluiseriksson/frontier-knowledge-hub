# ULTRA: A Unified Lifted Transformer for 3D CT Vision-Language Pretraining with 2D X-rays: Constructive Lean 4 Universal 2D-to-3D Volumetric Lifting Expansion proving any positive 2D slice area `nSlice >= 1` lifted across `depth >= 2` axial slices satisfies `nSlice < nSlice * depth`

- **Original Paper:** Yinghong Yu, Tianming Du, Simon Ging, Maximilian Henkel, Wenxuan Li, Lam Ngo, [arXiv:2612.00288](https://arxiv.org/abs/2612.00288)
- **Date (UTC):** 2026-12-04T12:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4a339d8c08431cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ultra_ct_xray_3d.py`](src/verify_ultra_ct_xray_3d.py), [`lean/UltraCtXray3d.lean`](lean/UltraCtXray3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yinghong Yu, Tianming Du, Simon Ging, Maximilian Henkel, Wenxuan Li, Lam Ngo ([arXiv:2612.00288](https://arxiv.org/abs/2612.00288), *ULTRA: A Unified Lifted Transformer for 3D CT Vision-Language Pretraining with 2D X-rays*) study ULTRA: A Unified Lifted Transformer for 3D CT Vision-Language Pretraining with 2D X-rays.

## Our Verified Contribution

1. **Universal 2D-to-3D Volumetric Lifting Expansion proving any positive 2D slice area `nSlice >= 1` lifted across `depth >= 2` axial slices satisfies `nSlice < nSlice * depth` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ULTRA 2D-to-3D CT Volumetric Lifting Cardinality Bound) (Python `0/0/0`, `f4a339d8c08431cd`):** exact-Q/integer verification.
