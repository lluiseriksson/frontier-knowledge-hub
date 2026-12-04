# Trajectory Drift Guides Dynamic Inference for Image Restoration: Constructive Lean 4 Universal adaptive-schedule savings proving allocating fewer steps (`sE < sH`) to `1 <= nE` low-drift spatial regions strictly beats a shared uniform high-step schedule (`nE * sE + nH * sH < (nE + nH) * sH`)

- **Original Paper:** Qi Yu, Hanlin Wu, Xiaohui Sun, [arXiv:2612.02943](https://arxiv.org/abs/2612.02943)
- **Date (UTC):** 2026-12-04T04:51:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f7282efef978bda`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_traj_drift_rest.py`](src/verify_traj_drift_rest.py), [`lean/TrajDriftRest.lean`](lean/TrajDriftRest.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qi Yu, Hanlin Wu, Xiaohui Sun ([arXiv:2612.02943](https://arxiv.org/abs/2612.02943), *Trajectory Drift Guides Dynamic Inference for Image Restoration*) study Trajectory Drift Guides Dynamic Inference for Image Restoration.

## Our Verified Contribution

1. **Universal adaptive-schedule savings proving allocating fewer steps (`sE < sH`) to `1 <= nE` low-drift spatial regions strictly beats a shared uniform high-step schedule (`nE * sE + nH * sH < (nE + nH) * sH`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Trajectory-Drift Spatially Adaptive Image-Restoration Compute Dominance) (Python `0/0/0`, `1f7282efef978bda`):** exact-Q/integer verification.
