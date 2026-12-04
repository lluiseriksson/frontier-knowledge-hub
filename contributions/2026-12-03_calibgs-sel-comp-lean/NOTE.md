# CalibGS: Calibrated Selective Geometric Completion for 3D Gaussian Splatting: Constructive Lean 4 Universal selective-densification bound proving gating candidate Gaussians (`nAdd + nRej = nCand`) with `1 <= nRej` low-evidence rejections strictly caps primitive growth below blind densification (`nAdd < nCand`)

- **Original Paper:** Yizhao Wang, [arXiv:2612.03163](https://arxiv.org/abs/2612.03163)
- **Date (UTC):** 2026-12-04T04:51:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`330eb81e702f5cb5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_calibgs_sel_comp.py`](src/verify_calibgs_sel_comp.py), [`lean/CalibgsSelComp.lean`](lean/CalibgsSelComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yizhao Wang ([arXiv:2612.03163](https://arxiv.org/abs/2612.03163), *CalibGS: Calibrated Selective Geometric Completion for 3D Gaussian Splatting*) study CalibGS: Calibrated Selective Geometric Completion for 3D Gaussian Splatting.

## Our Verified Contribution

1. **Universal selective-densification bound proving gating candidate Gaussians (`nAdd + nRej = nCand`) with `1 <= nRej` low-evidence rejections strictly caps primitive growth below blind densification (`nAdd < nCand`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CalibGS Selective Multi-View Completion Floater-Rejection Bound) (Python `0/0/0`, `330eb81e702f5cb5`):** exact-Q/integer verification.
