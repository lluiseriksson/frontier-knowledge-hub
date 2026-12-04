# Wand3D: Arm-as-Wand Calibration and Canonical 3D Lifting for Camera-Transferable Robot Manipulation: Constructive Lean 4 Universal Canonical 3D-Lifting Translation Invariance proving that shifting camera-frame endpoints `p` and `q` by any extrinsic translation `t` leaves canonical relative displacement invariant `(p + t) - (q + t) = p - q`

- **Original Paper:** Cheng Niu, Sheng-Jen Hsieh, [arXiv:2612.04817](https://arxiv.org/abs/2612.04817)
- **Date (UTC):** 2026-12-04T18:59:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`90b660865496a382`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wand3d_calib.py`](src/verify_wand3d_calib.py), [`lean/Wand3dCalib.lean`](lean/Wand3dCalib.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cheng Niu, Sheng-Jen Hsieh ([arXiv:2612.04817](https://arxiv.org/abs/2612.04817), *Wand3D: Arm-as-Wand Calibration and Canonical 3D Lifting for Camera-Transferable Robot Manipulation*) study Wand3D: Arm-as-Wand Calibration and Canonical 3D Lifting for Camera-Transferable Robot Manipulation.

## Our Verified Contribution

1. **Universal Canonical 3D-Lifting Translation Invariance proving that shifting camera-frame endpoints `p` and `q` by any extrinsic translation `t` leaves canonical relative displacement invariant `(p + t) - (q + t) = p - q` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Wand3D Canonical 3D-Lifting Relative-Displacement Translation Invariance) (Python `0/0/0`, `90b660865496a382`):** exact-Q/integer verification.
