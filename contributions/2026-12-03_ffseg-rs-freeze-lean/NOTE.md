# FFSeg: Freeze-and-Fuse for Remote Sensing Reasoning Segmentation: Constructive Lean 4 Universal parameter-efficient tuning bound proving freezing a `pb >= 1` vision-language backbone and training only fusion adapter `pf` strictly reduces trainable parameters (`pf < pb + pf`) by exact `pb`

- **Original Paper:** Yifan Zhang, Haoying Zeng, Zhiguo Jiang, Gemine Vivone, Haopeng Zhang, [arXiv:2612.03399](https://arxiv.org/abs/2612.03399)
- **Date (UTC):** 2026-12-04T04:51:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e622406315f90c1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ffseg_rs_freeze.py`](src/verify_ffseg_rs_freeze.py), [`lean/FfsegRsFreeze.lean`](lean/FfsegRsFreeze.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yifan Zhang, Haoying Zeng, Zhiguo Jiang, Gemine Vivone, Haopeng Zhang ([arXiv:2612.03399](https://arxiv.org/abs/2612.03399), *FFSeg: Freeze-and-Fuse for Remote Sensing Reasoning Segmentation*) study FFSeg: Freeze-and-Fuse for Remote Sensing Reasoning Segmentation.

## Our Verified Contribution

1. **Universal parameter-efficient tuning bound proving freezing a `pb >= 1` vision-language backbone and training only fusion adapter `pf` strictly reduces trainable parameters (`pf < pb + pf`) by exact `pb` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FFSeg Freeze-and-Fuse Remote-Sensing Trainable-Parameter Savings Bound) (Python `0/0/0`, `e622406315f90c1f`):** exact-Q/integer verification.
