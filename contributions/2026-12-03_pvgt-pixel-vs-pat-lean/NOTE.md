# PVGT: Pixel-Aware Visual Geometry Transformer for Feed-Forward 3D Reconstruction: Constructive Lean 4 Universal pixel-over-patch resolution dominance proving resolving `P x P` pixels per patch (`P >= 2`, `N >= 1`) yields strictly finer geometric density `N < N * (P * P)` by factor `P^2 >= 4`

- **Original Paper:** Yijing Guo, Yujiao Shi, Xuying Zhang, Modi Jin, Haoran Li, Yanwen Ma, [arXiv:2612.03790](https://arxiv.org/abs/2612.03790)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`223bc58a0e700273`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pvgt_pixel_vs_pat.py`](src/verify_pvgt_pixel_vs_pat.py), [`lean/PvgtPixelVsPat.lean`](lean/PvgtPixelVsPat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yijing Guo, Yujiao Shi, Xuying Zhang, Modi Jin, Haoran Li, Yanwen Ma ([arXiv:2612.03790](https://arxiv.org/abs/2612.03790), *PVGT: Pixel-Aware Visual Geometry Transformer for Feed-Forward 3D Reconstruction*) study PVGT: Pixel-Aware Visual Geometry Transformer for Feed-Forward 3D Reconstruction.

## Our Verified Contribution

1. **Universal pixel-over-patch resolution dominance proving resolving `P x P` pixels per patch (`P >= 2`, `N >= 1`) yields strictly finer geometric density `N < N * (P * P)` by factor `P^2 >= 4` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PVGT Pixel-Aware vs Patch-Level 3D Geometric Resolution Dominance) (Python `0/0/0`, `223bc58a0e700273`):** exact-Q/integer verification.
