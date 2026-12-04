# Investigating the Robustness of Multi-Model Driving Perception to a Joint Physical Patch: Constructive Lean 4 Universal tri-head robustness criterion proving joint physical-patch disruption `eFlow + eDepth + eSeg` vanishes IFF optical flow, monocular depth, and semantic segmentation all stay undisrupted (`eFlow = 0 /\ eDepth = 0 /\ eSeg = 0`)

- **Original Paper:** Sergey Muravlev, Sergey Lavrushkin, Daniel Kanta, Georgii Bychkov, Dmitriy Vatolin, [arXiv:2612.02676](https://arxiv.org/abs/2612.02676)
- **Date (UTC):** 2026-12-04T04:51:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd85b3e680cf02e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_joint_patch_drv.py`](src/verify_joint_patch_drv.py), [`lean/JointPatchDrv.lean`](lean/JointPatchDrv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sergey Muravlev, Sergey Lavrushkin, Daniel Kanta, Georgii Bychkov, Dmitriy Vatolin ([arXiv:2612.02676](https://arxiv.org/abs/2612.02676), *Investigating the Robustness of Multi-Model Driving Perception to a Joint Physical Patch*) study Investigating the Robustness of Multi-Model Driving Perception to a Joint Physical Patch.

## Our Verified Contribution

1. **Universal tri-head robustness criterion proving joint physical-patch disruption `eFlow + eDepth + eSeg` vanishes IFF optical flow, monocular depth, and semantic segmentation all stay undisrupted (`eFlow = 0 /\ eDepth = 0 /\ eSeg = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Model Driving Perception Joint Physical-Patch Robustness Equivalence) (Python `0/0/0`, `dd85b3e680cf02e8`):** exact-Q/integer verification.
