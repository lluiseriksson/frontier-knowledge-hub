# Coarse-to-Refine: Trajectory Self-Refinement in Single Autoregressive Pass for Driving VLA: Constructive Lean 4 Universal Single-Pass Trajectory-Refinement Contraction proving positive refinement reduction `drop >= 1` with `eRef + drop = eCoarse` yields strict trajectory-error improvement `eRef < eCoarse ∧ eCoarse - eRef = drop`

- **Original Paper:** Canyu Chen, Yuguang Yang, Jianing Pang, Zhewen Tan, Cheng Chi, Chunyang Liu, Kehua Sheng, Linlin Yang, Xiaoyan Luo, Bo Zhang, Yan Wang, Baochang Zhang, [arXiv:2612.04922](https://arxiv.org/abs/2612.04922)
- **Date (UTC):** 2026-12-04T18:59:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21ab21bb1a993bac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coarse2ref_drv.py`](src/verify_coarse2ref_drv.py), [`lean/Coarse2refDrv.lean`](lean/Coarse2refDrv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Canyu Chen, Yuguang Yang, Jianing Pang, Zhewen Tan, Cheng Chi, Chunyang Liu, Kehua Sheng, Linlin Yang, Xiaoyan Luo, Bo Zhang, Yan Wang, Baochang Zhang ([arXiv:2612.04922](https://arxiv.org/abs/2612.04922), *Coarse-to-Refine: Trajectory Self-Refinement in Single Autoregressive Pass for Driving VLA*) study Coarse-to-Refine: Trajectory Self-Refinement in Single Autoregressive Pass for Driving VLA.

## Our Verified Contribution

1. **Universal Single-Pass Trajectory-Refinement Contraction proving positive refinement reduction `drop >= 1` with `eRef + drop = eCoarse` yields strict trajectory-error improvement `eRef < eCoarse ∧ eCoarse - eRef = drop` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coarse-to-Refine Single-Pass Driving VLA Trajectory-Error Contraction) (Python `0/0/0`, `21ab21bb1a993bac`):** exact-Q/integer verification.
