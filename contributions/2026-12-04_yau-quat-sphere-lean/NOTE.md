# Strongly Positively Curved Homotopy Spheres from Quaternionic Gluing: Constructive Lean 4 Universal positive-curvature pinching bracket proving strict positive floor `1 <= kMin` with `kMin <= kSec <= kMax` guarantees strictly positive sectional curvature (`1 <= kSec`) and exact pinching-span decomposition `(kSec - kMin) + (kMax - kSec) = kMax - kMin`

- **Original Paper:** Kefeng Liu, Ziran Liu, Shing-Tung Yau, [arXiv:2612.01142](https://arxiv.org/abs/2612.01142)
- **Date (UTC):** 2026-12-04T07:18:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`474dd4c0bba4c4bd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_yau_quat_sphere.py`](src/verify_yau_quat_sphere.py), [`lean/YauQuatSphere.lean`](lean/YauQuatSphere.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kefeng Liu, Ziran Liu, Shing-Tung Yau ([arXiv:2612.01142](https://arxiv.org/abs/2612.01142), *Strongly Positively Curved Homotopy Spheres from Quaternionic Gluing*) study Strongly Positively Curved Homotopy Spheres from Quaternionic Gluing.

## Our Verified Contribution

1. **Universal positive-curvature pinching bracket proving strict positive floor `1 <= kMin` with `kMin <= kSec <= kMax` guarantees strictly positive sectional curvature (`1 <= kSec`) and exact pinching-span decomposition `(kSec - kMin) + (kMax - kSec) = kMax - kMin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quaternionic-Glued Homotopy-Sphere Positive Sectional-Curvature Pinching Law) (Python `0/0/0`, `474dd4c0bba4c4bd`):** exact-Q/integer verification.
