# AFM metrology for 3D high aspect ratio semiconductor structures: Constructive Lean 4 Universal Trench-Depth Visibility proving total HAR trench depth `hTr` partitioned into AFM-tip-resolved depth `hRes` and tip-dilation blind corner zone `1 <= hDead` (`hRes + hDead = hTr`) satisfies `hRes < hTr` and `hTr - hRes = hDead`.

- **Original Paper:** Hokyun Chin, Shihwei Yu, Lucas Rencker et al., [arXiv:2611.34507](https://arxiv.org/abs/2611.34507)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed801f0a0be8c4a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_afm_3d_har_met.py`](src/verify_afm_3d_har_met.py), [`lean/Afm3dHarMet.lean`](lean/Afm3dHarMet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hokyun Chin, Shihwei Yu, Lucas Rencker et al. ([arXiv:2611.34507](https://arxiv.org/abs/2611.34507), *AFM metrology for 3D high aspect ratio semiconductor structures*) study AFM metrology for 3D high aspect ratio semiconductor structures.

## Our Verified Contribution

1. **Universal Trench-Depth Visibility proving total HAR trench depth `hTr` partitioned into AFM-tip-resolved depth `hRes` and tip-dilation blind corner zone `1 <= hDead` (`hRes + hDead = hTr`) satisfies `hRes < hTr` and `hTr - hRes = hDead`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D High-Aspect-Ratio Semiconductor Trench AFM Tip-Reach Depth Partition) (Python `0/0/0`, `ed801f0a0be8c4a3`):** exact-Q/integer verification.
