# MDGS: Leveraging Temporal Consistency through Motion Dictionary Learning for Dynamic Gaussian Splatting: Constructive Lean 4 Universal Motion-Basis Compression Bound proving factoring `nT` per-frame motion trajectories of `nG >= 1` Gaussians onto `k < nT` shared motion-dictionary atoms strictly lowers per-Gaussian trajectory parameters `nG * k < nG * nT`

- **Original Paper:** The Hiep Nguyen, Thanh Trieu Le Vo, Minh Phuc Nguyen, Duc Dung Nguyen, [arXiv:2612.05465](https://arxiv.org/abs/2612.05465)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04eb40a009a56212`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mdgs_motion_dict.py`](src/verify_mdgs_motion_dict.py), [`lean/MdgsMotionDict.lean`](lean/MdgsMotionDict.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

The Hiep Nguyen, Thanh Trieu Le Vo, Minh Phuc Nguyen, Duc Dung Nguyen ([arXiv:2612.05465](https://arxiv.org/abs/2612.05465), *MDGS: Leveraging Temporal Consistency through Motion Dictionary Learning for Dynamic Gaussian Splatting*) study MDGS: Leveraging Temporal Consistency through Motion Dictionary Learning for Dynamic Gaussian Splatting.

## Our Verified Contribution

1. **Universal Motion-Basis Compression Bound proving factoring `nT` per-frame motion trajectories of `nG >= 1` Gaussians onto `k < nT` shared motion-dictionary atoms strictly lowers per-Gaussian trajectory parameters `nG * k < nG * nT` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MDGS Motion-Dictionary Dynamic Gaussian Splatting Parameter-Compression Bound) (Python `0/0/0`, `04eb40a009a56212`):** exact-Q/integer verification.
