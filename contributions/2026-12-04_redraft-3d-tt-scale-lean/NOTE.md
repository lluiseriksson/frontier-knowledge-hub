# Redraft, Don't Resample: When Test-Time Compute Scales in Generative 3D Reconstruction: Constructive Lean 4 Universal test-time redraft dominance proving running one initial 3D pass `cInit` plus `1 <= K` cheaper redrafts (`cRed < cInit`) strictly beats `K + 1` full resamplings (`cInit + K * cRed < (K + 1) * cInit`)

- **Original Paper:** Xinrun Li, Jianyun Xu, Xingliang Liu, Xianming Zeng, Su Wang, Varun Ojha, [arXiv:2612.01457](https://arxiv.org/abs/2612.01457)
- **Date (UTC):** 2026-12-04T09:45:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87eed3b05ab45b86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_redraft_3d_tt_scale.py`](src/verify_redraft_3d_tt_scale.py), [`lean/Redraft3dTtScale.lean`](lean/Redraft3dTtScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinrun Li, Jianyun Xu, Xingliang Liu, Xianming Zeng, Su Wang, Varun Ojha ([arXiv:2612.01457](https://arxiv.org/abs/2612.01457), *Redraft, Don't Resample: When Test-Time Compute Scales in Generative 3D Reconstruction*) study Redraft, Don't Resample: When Test-Time Compute Scales in Generative 3D Reconstruction.

## Our Verified Contribution

1. **Universal test-time redraft dominance proving running one initial 3D pass `cInit` plus `1 <= K` cheaper redrafts (`cRed < cInit`) strictly beats `K + 1` full resamplings (`cInit + K * cRed < (K + 1) * cInit`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generative 3D Test-Time Redrafting vs Full-Resampling Dominance) (Python `0/0/0`, `87eed3b05ab45b86`):** exact-Q/integer verification.
