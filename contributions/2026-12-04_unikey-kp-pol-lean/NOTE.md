# UniKey: Keypoints as a Unified Interface for Scalable Data Generation and Policy Learning: Constructive Lean 4 Universal 3D-Keypoint Representation Savings proving replacing `nPts` dense 3D scene points with `kKp < nPts` semantic keypoints strictly cuts 3D coordinate state size `3 * kKp < 3 * nPts`

- **Original Paper:** Yuan Fang, Yixuan Wang, Peng-Hao Hsu, Richard Cheng, Changxi Zheng, Katherine Liu, Yunzhu Li, [arXiv:2612.05265](https://arxiv.org/abs/2612.05265)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`08b830cd5ab94518`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unikey_kp_pol.py`](src/verify_unikey_kp_pol.py), [`lean/UnikeyKpPol.lean`](lean/UnikeyKpPol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan Fang, Yixuan Wang, Peng-Hao Hsu, Richard Cheng, Changxi Zheng, Katherine Liu, Yunzhu Li ([arXiv:2612.05265](https://arxiv.org/abs/2612.05265), *UniKey: Keypoints as a Unified Interface for Scalable Data Generation and Policy Learning*) study UniKey: Keypoints as a Unified Interface for Scalable Data Generation and Policy Learning.

## Our Verified Contribution

1. **Universal 3D-Keypoint Representation Savings proving replacing `nPts` dense 3D scene points with `kKp < nPts` semantic keypoints strictly cuts 3D coordinate state size `3 * kKp < 3 * nPts` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UniKey Unified 3D-Keypoint State-Representation Compression Bound) (Python `0/0/0`, `08b830cd5ab94518`):** exact-Q/integer verification.
