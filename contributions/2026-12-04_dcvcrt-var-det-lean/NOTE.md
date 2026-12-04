# Task-Oriented Variable-Rate DCVC-RT for Object Detection: Constructive Lean 4 Universal Variable-Rate Bitrate Savings proving compressing background regions by `bSave >= 1` (`bTask + bSave = bFull`) across `nFrames >= 1` video frames strictly reduces stream size `nFrames * bTask < nFrames * bFull`

- **Original Paper:** Dang Bui Dinh, Truong Vu Xuan, Duy Pham The, An Nguyen Thanh, Xiem Hoang Van, Minh Do Ngoc, [arXiv:2612.04981](https://arxiv.org/abs/2612.04981)
- **Date (UTC):** 2026-12-04T18:59:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e31b1281080f1943`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dcvcrt_var_det.py`](src/verify_dcvcrt_var_det.py), [`lean/DcvcrtVarDet.lean`](lean/DcvcrtVarDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dang Bui Dinh, Truong Vu Xuan, Duy Pham The, An Nguyen Thanh, Xiem Hoang Van, Minh Do Ngoc ([arXiv:2612.04981](https://arxiv.org/abs/2612.04981), *Task-Oriented Variable-Rate DCVC-RT for Object Detection*) study Task-Oriented Variable-Rate DCVC-RT for Object Detection.

## Our Verified Contribution

1. **Universal Variable-Rate Bitrate Savings proving compressing background regions by `bSave >= 1` (`bTask + bSave = bFull`) across `nFrames >= 1` video frames strictly reduces stream size `nFrames * bTask < nFrames * bFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Task-Oriented Variable-Rate DCVC-RT Bitrate-Allocation Savings Bound) (Python `0/0/0`, `e31b1281080f1943`):** exact-Q/integer verification.
